# Ravikiran Keshava Murthy, BVSc, MVSc, PhD

**Data scientist, epidemiologist, and veterinarian** · [LinkedIn](https://www.linkedin.com/in/ravikiran-keshava-murthy-4a2904106/) · [Google Scholar](https://scholar.google.com/citations?user=4ynNggoAAAAJ&hl=en) · [Live apps on Posit](https://connect.posit.cloud/ravikiran072)

I build models and interactive tools to help public health teams decide where to invest in prevention. My work spans **statistical analysis, machine learning, forecasting, and health economics**. I use Python, R, and SQL for analysis and build dashboards in Shiny and Streamlit.

## Public health analytics at CDC

I’ve led analyses of vaccination costs and disease burden. I’ve presented the findings to CDC leaders, state and local health departments, public health officials in partner countries, and international organizations such as the World Health Organization. I maintain surveillance code on [CDC GitLab](https://git.cdc.gov/mfl3), where access to individual repositories may vary.

## Public demos on Posit Connect Cloud

| Decision | Interactive example |
| :--- | :--- |
| **What is the value of a public health service?** | [U.S. economic analysis](https://ravikiran072-epiaid26-rabies-economics.share.connect.posit.cloud/) compares costs and benefits with and without public health testing and risk assessments. |
| **Did cases rise, or did testing increase?** | [National surveillance](https://ravikiran072-rabies-epiaid26-trend.share.connect.posit.cloud/) shows positive counts, testing volume and positivity across 49 reporting areas. |
| **Can we combine these reports?** | [California county surveillance](https://ravikiran072-rabies-epiaid26-ca-trend.share.connect.posit.cloud/) checks reporting dates and missing observations before pooling county results. |

## Selected research and code

- **Budget impact.** The [Bengaluru economic evaluation](https://github.com/ravikiran072/bengaluru-rabiesecon) projects **$1.42 million in additional costs** over five years versus the baseline vaccination program, discounted at 3%. [Reproduce the estimates](https://github.com/ravikiran072/bengaluru-rabiesecon#reproduce-the-report-results).
- **Forecasting.** In [a study across eight countries](https://publichealth.jmir.org/2025/1/e59971/), my coauthors and I compared nine forecasting models for six diseases. The best model varied by disease and location.

## Model validation: Is one more predictor worth keeping?

In a [county-level random forest model](https://github.com/ravikiran072/rrv-model2-streamlit#habitat-fit-and-reproducibility), adding a fourteenth predictor reduced absolute error in **41 of 72 counties**. The two validation methods gave different answers.

![Root mean squared error fell 2.04% on the holdout but rose 0.78% in training cross-validation.](https://raw.githubusercontent.com/ravikiran072/ravikiran072/main/validation/error-change.svg)

The researchers reused the holdout during development. Before recommending the more complex model for a new region, I’d test both versions on entire regions excluded from training.

[Review the comparison and run the Python and SQL checks](https://github.com/ravikiran072/ravikiran072/tree/main/validation) · [Read my research on machine learning with limited surveillance data](https://www.nature.com/articles/s41598-024-76089-3)
