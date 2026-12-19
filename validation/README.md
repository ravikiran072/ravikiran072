# Does a fourteenth predictor improve the model?

**Decision:** Keep the simpler forest as the benchmark. The extra predictor looks promising on one split, but the results do not establish an improvement in new regions.

This check compares two random forests from the [county modeling project](https://github.com/ravikiran072/rrv-model2-streamlit/tree/252957a94585ffc839d3a05d2f85552c385d71ed). The original uses 13 inputs. The second adds the percentage of the county covered by mapped sewersheds. Both estimate the same habitat score. The score is not an annual disease probability.

![Relative change in root mean squared error across two evaluation methods](error-change.svg)

| Evaluation | 13 inputs | 14 inputs | Relative change |
| :--- | ---: | ---: | ---: |
| Holdout: root mean squared error | 0.208758 | 0.204503 | −2.04% |
| Holdout: mean absolute error | 0.168164 | 0.164438 | −2.22% |
| Training folds: mean root mean squared error | 0.224393 | 0.226139 | +0.78% |

Lower values are better. Each percentage compares the two models **within the same row**, using unrounded values. The holdout and training folds cover different observations.

## What the average hides

The 72 counties appear in both sets of held-out predictions, so we can compare each county with itself. Absolute error fell in 41 counties and rose in 31. Counting wins shows how broadly the improvement was distributed; root mean squared error gives greater weight to large misses.

The model developers used 643 counties for tuning and a random holdout of 72 counties. They reused that holdout during development. The small gain on those 72 counties may not carry over to unseen areas, and the training folds were used to choose model settings. Neither estimate is an independent test of geographic transfer.

**Next decision:** Set a minimum useful reduction in error before testing. Leave whole regions out of training, evaluate both models on those same regions and compare the distribution of errors across regions. Keep the extra input only if the improvement justifies the cost of sourcing and maintaining it.

## Reproduce the comparison

Run from this directory with Python 3.10 or later and internet access. No packages or account credentials are required.

```bash
python compare.py
```

[Python](compare.py) reads two files from a fixed public revision. [SQLite](compare.sql) pairs errors for each county and computes the summaries. The script verifies the holdout size and both error metrics against the published results. It reads the training cross-validation summaries directly. It does not retrain either model.

- [Paired holdout predictions](https://github.com/ravikiran072/rrv-model2-streamlit/blob/252957a94585ffc839d3a05d2f85552c385d71ed/provenance/habitat_holdout_predictions_72.csv)
- [Reported scores and validation design](https://github.com/ravikiran072/rrv-model2-streamlit/blob/252957a94585ffc839d3a05d2f85552c385d71ed/provenance/habitat_validation_results.json)

[Back to profile](https://github.com/ravikiran072)
