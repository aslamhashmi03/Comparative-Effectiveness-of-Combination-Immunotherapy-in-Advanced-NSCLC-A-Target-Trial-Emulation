#Step 1: Seting Up Synthetic DatasetReal claims data uses structured coding logic. Using Python to generate a high-fidelity synthetic cohort that mimics standard oncology billing structures (ICD-10, CPT, and HCPCS codes). 

import pandas as pd
import numpy as np

# Set seed for reproducibility
np.random.seed(42)
n_patients = 500

# 1. Generate Baseline Demographics
patient_ids = [f"PT_{str(i).zfill(4)}" for i in range(1, n_patients + 1)]
age = np.random.normal(loc=67, scale=8, size=n_patients).astype(int) # Oncology skew
gender = np.random.choice(['F', 'M'], size=n_patients, p=[0.45, 0.55])
insurance = np.random.choice(['Medicare FFS', 'Medicare Advantage', 'Commercial'], size=n_patients, p=[0.6, 0.2, 0.2])

# 2. Assign Exposure (Treatment Cohorts)
# Cohort 1: Chemo + Immuno (J-codes like J9171 + J9271)
# Cohort 0: Chemo Alone (J-codes like J9171)
treatment_cohort = np.random.choice([0, 1], size=n_patients, p=[0.5, 0.5])

# 3. Simulate Survival / Time-to-Event Data (Months to Hospitalization)
base_months = np.random.exponential(scale=14, size=n_patients)
treatment_effect = np.where(treatment_cohort == 1, np.random.exponential(scale=22, size=n_patients), base_months)
time_to_event = np.clip(treatment_effect, 1, 36).round(1) # Cap at a 3-year study window

# 4. Determine Event Status (Censoring)
# 1 = Hospitalized during study window, 0 = Censored (reached end of study safely)
event_observed = np.where(time_to_event >= 36, 0, np.random.choice([1, 0], size=n_patients, p=[0.85, 0.15]))

# Combine into Master RWD Frame
rwd_df = pd.DataFrame({
    'patient_id': patient_ids,
    'age': age,
    'gender': gender,
    'insurance_type': insurance,
    'icd10_dx': 'C34.90', # NSCLC code
    'is_immuno_treated': treatment_cohort,
    'months_to_hospitalization': time_to_event,
    'hospitalization_event': event_observed
})

print(f"Successfully simulated {len(rwd_df)} oncology patient records!")
print(rwd_df.head())

rwd_df.to_csv("rwd_df.csv", index=False)


#Step 2: Comparative RWE Analysis.

#!pip install lifelines matplotlib    - install libraries if needed

from lifelines import KaplanMeierFitter, CoxPHFitter
import matplotlib.pyplot as plt

# 1. Initialize Kaplan-Meier Fitter
kmf_chemo = KaplanMeierFitter()
kmf_immuno = KaplanMeierFitter()

# Split datasets
chemo_group = rwd_df[rwd_df['is_immuno_treated'] == 0]
immuno_group = rwd_df[rwd_df['is_immuno_treated'] == 1]

# 2. Fit the Survival Models (Time-to-Hospitalization Free Survival)
kmf_chemo.fit(chemo_group['months_to_hospitalization'], event_observed=chemo_group['hospitalization_event'], label='Chemotherapy Alone')
kmf_immuno.fit(immuno_group['months_to_hospitalization'], event_observed=immuno_group['hospitalization_event'], label='Chemo + Immunotherapy')

# 3. Calculate Cox Proportional Hazards (Adjusting for baseline Age and Gender)
cph = CoxPHFitter()
# Prepare dataframe for regression (convert categorical gender to numeric)
analysis_df = rwd_df[['age', 'gender', 'is_immuno_treated', 'months_to_hospitalization', 'hospitalization_event']].copy()
analysis_df['is_male'] = np.where(analysis_df['gender'] == 'M', 1, 0)
analysis_df = analysis_df.drop(columns=['gender'])

cph.fit(analysis_df, duration_col='months_to_hospitalization', event_col='hospitalization_event')
cph.print_summary()


#Step 3: Plot survival graph using matplotlib 

plt.figure(figsize=(10, 6))
kmf_chemo.plot_survival_function(ci_show=True, color='crimson', linestyle='--')
kmf_immuno.plot_survival_function(ci_show=True, color='teal')

plt.title('Real-World Hospitalization-Free Survival: Advanced NSCLC Cohorts', fontsize=14, fontweight='bold')
plt.xlabel('Months Following Initial Treatment Session', fontsize=12)
plt.ylabel('Probability of Remaining Out-of-Hospital', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.xlim(0, 36)
plt.ylim(0, 1.05)
plt.legend(loc='lower left', fontsize=11)
plt.tight_layout()
plt.show()
