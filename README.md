<div align="center">
  <a href="https://github.com">
    <img src="https://images.unsplash.com" width="100%" alt="Statistical Analysis Banner">
  </a>

  # 📊 Infection-Strain-ChiSquare-Analysis
  ### Statistical Independence Test & Predictive Validation
  
  **Data Strategist | Machine Learning & Statistical Inference**
  
  [![GitHub Portfolio](https://img.shields.io)](https://github.com)
  [![LinkedIn](https://img.shields.io)](https://www.linkedin.com)
</div>

---

## 🔬 Project Overview
This repository contains a specialized statistical analysis used to validate the independence between **Habitat Type** and **Viral Strains**. This methodology is critical in **Fintech and Retail** for feature selection and determining if specific variables (like "Device Type" in Fraud) have a statistically significant impact on outcomes.


# Statistical Inference: Chi-square Test for Independence 📊🧬

## Executive Summary
This project presents a rigorous statistical analysis to determine if there is a significant relationship between **Habitat Type** (Riparian vs. Terrestrial) and **Viral Strains** (Strain X vs. Strain Y). Using a $2 \times 2$ contingency table, I performed a Chi-square ($\chi^2$) test for independence.

## 1. Data Extraction & Observed Frequencies (O)
The following observed counts were extracted from the dataset:


| Habitat Type | Strain X | Strain Y | Row Total |
|--------------|----------|----------|-----------|
| **Riparian** | 60       | 40       | **100**   |
| **Terrestrial**| 40       | 80       | **120**   |
| **Column Total**| **100**  | **120**  | **N = 220**|

## 2. Calculation of Expected Frequencies (E)
Using the formula: $E = \frac{(\text{Row Total} \times \text{Column Total})}{\text{Grand Total}}$

- **E_11 (Riparian/Strain X):** $(100 \times 100) / 220 = 45.455$
- **E_12 (Riparian/Strain Y):** $(100 \times 120) / 220 = 54.545$
- **E_21 (Terrestrial/Strain X):** $(120 \times 100) / 220 = 54.545$
- **E_22 (Terrestrial/Strain Y):** $(120 \times 120) / 220 = 65.455$

## 3. Chi-square Components Calculation
Formula: $\frac{(O - E)^2}{E}$

1. **Riparian/Strain X:** $(60 - 45.455)^2 / 45.455 = 4.654$
2. **Riparian/Strain Y:** $(40 - 54.545)^2 / 54.545 = 3.879$
3. **Terrestrial/Strain X:** $(40 - 54.545)^2 / 54.545 = 3.879$
4. **Terrestrial/Strain Y:** $(80 - 65.455)^2 / 65.455 = 3.232$

## 4. Final Results
- **Chi-square Statistic ($\chi^2$):** $4.654 + 3.879 + 3.879 + 3.232 = \mathbf{15.64}$
- **Degrees of Freedom (df):** $(2-1) \times (2-1) = 1$
- **Significance Level ($\alpha$):** 0.05

## 5. Conclusion
Since the calculated $\chi^2$ (15.64) is significantly higher than the critical value (3.84), we reject the null hypothesis. There is a **statistically significant relationship** between the habitat type and the infection strain.

![Chi-Square Heatmap](chi_square_heatmap.png)
