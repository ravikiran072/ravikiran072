"""Compare two public random forest results. Python 3.10+, standard library only."""
import csv
import json
import math
import sqlite3
from pathlib import Path
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
REVISION = "252957a94585ffc839d3a05d2f85552c385d71ed"
BASE = f"https://raw.githubusercontent.com/ravikiran072/rrv-model2-streamlit/{REVISION}/provenance/"


def fetch(name):
    with urlopen(BASE + name, timeout=30) as response:
        return response.read().decode("utf-8-sig")


def score(rows):
    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        db.execute("""
            CREATE TABLE predictions (
                county_id TEXT PRIMARY KEY NOT NULL,
                target REAL NOT NULL,
                original REAL NOT NULL,
                extended REAL NOT NULL
            )
        """)
        db.executemany(
            "INSERT INTO predictions VALUES (?, ?, ?, ?)",
            ((row["FIPS"], float(row["training_target_1_minus_pfree"]),
              float(row["existing_forest"]), float(row["sewershed_added"])) for row in rows),
        )
        sql = (HERE / "compare.sql").read_text(encoding="utf-8")
        return dict(db.execute(sql).fetchone())


def main():
    rows = csv.DictReader(fetch("habitat_holdout_predictions_72.csv").splitlines())
    results = score(rows)
    reference = json.loads(fetch("habitat_validation_results.json"))
    tuning = {m["model"]: m["mean_random_CV_RMSE"] for m in reference["training_tuning"]}
    reported = {m["model"]: m for m in reference["holdout_results"]}
    models = ("existing_forest", "sewershed_added")
    for key, model in zip(("old", "new"), models):
        results[key + "_rmse"] = math.sqrt(results[key + "_mse"])
        if results["counties"] != reported[model]["n"]:
            raise ValueError("The holdout size differs from the published count.")
        for metric in ("rmse", "mae"):
            if not math.isclose(results[f"{key}_{metric}"], reported[model][metric.upper()], abs_tol=1e-9):
                raise ValueError(f"{model}: {metric} differs from the published result.")

    comparisons = [
        ("Holdout RMSE", results["old_rmse"], results["new_rmse"]),
        ("Holdout MAE", results["old_mae"], results["new_mae"]),
        ("Training CV RMSE", tuning[models[0]], tuning[models[1]]),
    ]
    print(f"{'Metric':<20} {'13 inputs':>10} {'14 inputs':>10} {'Change':>10}")
    for label, old, new in comparisons:
        print(f"{label:<20} {old:10.6f} {new:10.6f} {new / old - 1:+10.2%}")
    print(f"Absolute error fell in {results['improved']} of {results['counties']} counties "
          f"and rose in {results['worse']}.")
    print("The holdout was reused. These are descriptive comparisons, not an independent test.")


if __name__ == "__main__":
    main()
