# Comparative Effectiveness of Combination Immunotherapy in Advanced NSCLC: A Target Trial Emulation

## Executive Summary
This project evaluates the real-world impact of combination Chemotherapy + Immunotherapy vs. Chemotherapy alone on all-cause hospitalization among patients with advanced Non-Small Cell Lung Cancer (NSCLC). Utilizing a multi-payer synthetic observational cohort (N=500), this study emulates a target trial protocol to control for baseline demographic confounders and analyze survival outcomes in a real-world evidence (RWE) framework.

## Methodology & Statistical Framework
*   **Study Design:** Target Trial Emulation using a synthetic claims registry mimicking Medicare and Commercial data streams.
*   **Primary Endpoint:** Time-to-first-hospitalization (Months).
*   **Statistical Model:** Multivariate Cox Proportional Hazards (CPH) Regression with Breslow baseline hazard estimation.
*   **Censoring Handling:** Non-informative right-censoring implemented for patients reaching the 36-month study window or exiting the registry without an event (n=121).
*   **Confounder Adjustment:** Adjusted for baseline age and biological sex to isolate the true therapeutic effect.

## Key Findings & Statistical Takeaways
The model successfully processed 500 total observations with 379 observed events (75.8% event rate).

*   **Therapeutic Efficacy:** The addition of Immunotherapy yielded a highly statistically significant reduction in hospitalization risk. The adjusted **Hazard Ratio (HR) was 0.67** (95% CI [0.55, 0.82]; $z = -3.88$; p < 0.005). 
*   **Clinical Interpretation:** At any given point in time, advanced NSCLC patients treated with combination Chemotherapy + Immunotherapy experience a **33% reduction in the hazard of all-cause hospitalization** compared to the Chemotherapy-alone cohort.
*   **Covariate Analysis:** Baseline age (HR: 0.99, $p=0.15$) and biological sex (HR: 0.95, p=0.60) did not significantly impact the risk of hospitalization.
*   **Model Fit:** The Log-Likelihood Ratio Test (18.06 on 3 df, $p < 0.005$) indicates a statistically robust model fit over the null baseline. The model Concordance Index (C-index) was 0.56, highlighting the typical predictive ceiling found in claims data lacking deep clinical biomarkers (e.g., PD-L1 expression levels).

## Tech Stack & Advanced RWE Vocabulary
*   **Languages & Libraries:** Python (`pandas`, `numpy`, `lifelines`, `matplotlib`)
*   **Core RWE Core Concepts Demonstrated:** Time-to-Event Analysis, Right-Censored Data Handling, Confounder Adjustment via Cox Regression, Synthetic Observational Cohort Derivation, and Multi-Payer Billing Structures (ICD-10/CPT tracking logic).

## 📁 Repository Structure
*   `RWE_NSCLC_survival.py`: Main execution script containing data simulation, survival modeling, and visualization pipelines.
*   `rwe_summary.pdf`: Structured business and clinical report summarizing the analysis.
