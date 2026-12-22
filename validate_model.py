
import pandas as pd
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score
)

from src.data_loader import load_data


print("\nLOADING DATASETS...")

train = load_data(
    "statement_4/train/maintenance_notifications.parquet"
)

val = load_data(
    "statement_4/val/maintenance_notifications.parquet"
)

print("Training rows:", len(train))
print("Validation rows:", len(val))


# 1. CLEAN DATA

train = train.dropna(subset=["dt_maint_id"]).copy()
val = val.dropna(subset=["dt_maint_id"]).copy()

train["dt_maint_id"] = train["dt_maint_id"].astype(str)
val["dt_maint_id"] = val["dt_maint_id"].astype(str)


# 2. CREATE TRAINING FEATURES

train["breakdown"] = (
    train["notification_type"] == "Breakdown Maintenance"
).astype(int)

train["corrective"] = (
    train["notification_type"] == "Corrective Maintenance"
).astype(int)

train["preventive"] = (
    train["notification_type"] == "Preventive Maintenance"
).astype(int)

features = train.groupby("dt_maint_id").agg(
    breakdown_count=("breakdown", "sum"),
    corrective_count=("corrective", "sum"),
    preventive_count=("preventive", "sum")
).reset_index()


# 3. CALCULATE HISTORICAL RISK SCORES

features["risk_score"] = (
    features["breakdown_count"] * 5
    + features["corrective_count"] * 3
    + features["preventive_count"] * 0.3
)


# 4. CREATE VALIDATION TARGETS

val["target"] = val["notification_type"].isin([
    "Breakdown Maintenance",
    "Corrective Maintenance"
]).astype(int)

targets = val.groupby("dt_maint_id").agg(
    target=("target", "max")
).reset_index()


# 5. COMPARE TRAINING SCORES WITH VALIDATION TARGETS

evaluation = targets.merge(
    features[["dt_maint_id", "risk_score"]],
    on="dt_maint_id",
    how="left"
)

evaluation["risk_score"] = evaluation["risk_score"].fillna(0)

y_true = evaluation["target"]
scores = evaluation["risk_score"]


# 6. EVALUATION RESULTS

print("\n================================")
print("       VALIDATION RESULTS")
print("================================")

print("Maintenance IDs evaluated:", len(evaluation))
print("Positive cases:", int(y_true.sum()))
print("Negative cases:", int((y_true == 0).sum()))

if y_true.nunique() == 2:

    auc = roc_auc_score(y_true, scores)
    ap = average_precision_score(y_true, scores)

    print("\nROC-AUC:", round(auc, 4))
    print("Average Precision:", round(ap, 4))

    # Random-ranking baseline: positive-class prevalence
    baseline_ap = y_true.mean()
    print("Random-ranking AP baseline:", round(baseline_ap, 4))

    # Evaluate the top 10% of ranked maintenance IDs
    top_n = max(1, int(len(evaluation) * 0.10))

    top = evaluation.nlargest(top_n, "risk_score")

    precision = top["target"].mean()
    recall = top["target"].sum() / max(1, y_true.sum())

    print("\nTOP 10% RISK RANKING")
    print("Selected maintenance IDs:", len(top))
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))

else:
    print(
        "\nInsufficient positive and negative classes "
        "for ROC-AUC evaluation."
    )

print("\n================================")
print("VALIDATION COMPLETED")
print("================================")
