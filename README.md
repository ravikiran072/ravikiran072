# Ravikiran Keshava Murthy, BVSc, MVSc, PhD

**Data scientist and veterinarian** · [LinkedIn](https://www.linkedin.com/in/ravikiran-keshava-murthy-4a2904106/) · [Google Scholar](https://scholar.google.com/citations?user=4ynNggoAAAAJ&hl=en)

I build models and interactive tools to help public health teams decide where to invest in prevention. At CDC, I’ve led analyses of vaccination costs and disease burden and presented findings to decision-makers at CDC and the World Health Organization.

My work spans **machine learning, forecasting and health economics**. I use Python, R and SQL for analysis and build dashboards in Shiny and Streamlit.

## Selected work

| Decision | Project |
| :--- | :--- |
| **What would it cost to expand vaccination?** | [Bengaluru economic evaluation](https://github.com/ravikiran072/bengaluru-rabiesecon) projects **$1.42 million in additional costs** over five years versus the baseline program, discounted at 3%. [Reproduce the estimates](https://github.com/ravikiran072/bengaluru-rabiesecon#reproduce-the-report-results). |
| **Did cases rise, or did testing increase?** | The [national dashboard](https://ravikiran072-rabies-epiaid26-trend.share.connect.posit.cloud/) compares positive counts, testing volume and positivity across 49 reporting areas. The [California dashboard](https://01a289b5-fa10-1828-44bf-fdec97555bf3.share.connect.posit.cloud/) checks reporting dates before combining county results. |
| **Will one forecasting model work everywhere?** | In [a study across eight countries](https://publichealth.jmir.org/2025/1/e59971/), my coauthors and I compared nine forecasting models for six diseases. The best model varied by disease and location. |

## When is an extra predictor worth keeping?

In a [county-level random forest model](https://github.com/ravikiran072/rrv-model2-streamlit#habitat-fit-and-reproducibility), adding a fourteenth predictor reduced absolute error in **41 of 72 counties**. The two validation methods gave different answers.

![Root mean squared error fell 2.04% on the holdout but rose 0.78% in training cross-validation.](https://raw.githubusercontent.com/ravikiran072/ravikiran072/main/validation/error-change.svg)

The researchers reused the holdout during development. Before recommending the more complex model for a new region, I’d test both versions on entire regions excluded from training.

[Review the comparison and run the Python and SQL checks](https://github.com/ravikiran072/ravikiran072/tree/main/validation) · [Read my research on machine learning with limited surveillance data](https://www.nature.com/articles/s41598-024-76089-3)
