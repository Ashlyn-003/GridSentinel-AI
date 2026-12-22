
import os
import numpy as np
import pandas as pd

from sklearn.ensemble import IsolationForest
from data_loader import load_data


def build_risk_rankings():

    print("\nLoading maintenance data...")

    # 1. Load challenge datasets
    train = load_data(
        "statement_4/train/maintenance_notifications.parquet"
    )

    val = load_data(
        "statement_4/val/maintenance_notifications.parquet"
    )

    candidates = load_data(
        "statement_4/test/prediction_candidates.parquet"
    )

    reference_date = pd.Timestamp("2026-05-31")

    # 2. Combine historical records
    history = pd.concat(
        [train, val],
        ignore_index=True
    )

    history = history.dropna(
        subset=["dt_maint_id"]
    ).copy()

    history["dt_maint_id"] = (
        history["dt_maint_id"].astype(str).str.strip()
    )

    candidates = candidates.dropna(
        subset=["dt_maint_id"]
    ).copy()

    candidates["dt_maint_id"] = (
        candidates["dt_maint_id"].astype(str).str.strip()
    )

    history["malfunct_start"] = pd.to_datetime(
        history["malfunct_start"],
        errors="coerce"
    )

    # 3. Keep only historical events up to reference date
    history = history[
        history["malfunct_start"].notna()
        & (history["malfunct_start"] <= reference_date)
    ].copy()

    # 4. Aggregate maintenance history
    features = history.groupby("dt_maint_id").agg(

        breakdown_count=(
            "notification_type",
            lambda x: (x == "Breakdown Maintenance").sum()
        ),

        corrective_count=(
            "notification_type",
            lambda x: (x == "Corrective Maintenance").sum()
        ),

        preventive_count=(
            "notification_type",
            lambda x: (x == "Preventive Maintenance").sum()
        ),

        last_maintenance=("malfunct_start", "max"),

        total_notifications=("notification_type", "count")

    ).reset_index()

    # 5. Match candidates with historical maintenance
    result = candidates.merge(
        features,
        on="dt_maint_id",
        how="left",
        validate="one_to_one"
    )

    result["has_historical_match"] = (
        result["total_notifications"].notna()
    )

    count_columns = [
        "breakdown_count",
        "corrective_count",
        "preventive_count",
        "total_notifications"
    ]

    result[count_columns] = result[count_columns].fillna(0)

    # 6. Calculate maintenance recency
    result["days_since_maintenance"] = (
        reference_date - result["last_maintenance"]
    ).dt.days

    result["days_since_maintenance"] = (
        result["days_since_maintenance"]
        .fillna(365)
        .clip(lower=0)
    )

    # 7. Transparent maintenance priority score
    result["risk_score"] = (
        result["breakdown_count"] * 5
        + result["corrective_count"] * 3
        + result["preventive_count"] * 0.3
        + 1.5 * np.exp(
            -result["days_since_maintenance"] / 180
        )
    )

    # 8. ML-based anomaly detection
    print("\nRunning Isolation Forest anomaly detection...")

    ml_features = [
        "breakdown_count",
        "corrective_count",
        "preventive_count",
        "total_notifications",
        "days_since_maintenance"
    ]

    detector = IsolationForest(
        n_estimators=150,
        contamination=0.10,
        random_state=42
    )

    result["anomaly_prediction"] = detector.fit_predict(
        result[ml_features]
    )

    result["anomaly_status"] = result[
        "anomaly_prediction"
    ].map({
        -1: "UNUSUAL PATTERN",
        1: "NORMAL PATTERN"
    })

    result["anomaly_score"] = -detector.decision_function(
        result[ml_features]
    )

    # 9. Rank maintenance candidates
    result = result.sort_values(
        "risk_score",
        ascending=False
    ).reset_index(drop=True)

    result["risk_rank"] = np.arange(
        1,
        len(result) + 1
    )

    # 10. Assign priority levels
    if len(result) >= 10:

        result["risk_level"] = pd.qcut(
            result["risk_rank"],
            q=[0, 0.10, 0.30, 1],
            labels=["HIGH", "MEDIUM", "LOW"]
        )

    else:
        result["risk_level"] = "REVIEW"

    # 11. Generate maintenance recommendations
    def recommendation(row):

        if not row["has_historical_match"]:
            return (
                "Insufficient history: "
                "manual assessment required"
            )

        if row["breakdown_count"] > 0:
            return (
                "Priority inspection: "
                "review previous breakdown history"
            )

        if row["corrective_count"] > 0:
            return (
                "Inspect previously serviced components"
            )

        return "Routine preventive inspection"

    result["recommendation"] = result.apply(
        recommendation,
        axis=1
    )

    # 12. Generate explainable AI insights
    def explain_priority(row):

        reasons = []

        if row["breakdown_count"] > 0:
            reasons.append("Previous breakdown history")

        if row["corrective_count"] > 0:
            reasons.append("Previous corrective maintenance")

        if row["days_since_maintenance"] > 180:
            reasons.append("Long maintenance interval")

        if row["anomaly_status"] == "UNUSUAL PATTERN":
            reasons.append("Unusual historical pattern")

        if not row["has_historical_match"]:
            reasons.append("No historical maintenance match")

        if not reasons:
            reasons.append("Routine maintenance history")

        return "; ".join(reasons)

    result["priority_explanation"] = result.apply(
        explain_priority,
        axis=1
    )

    # 13. Add methodology declaration
    result["ranking_basis"] = (
        "Historical maintenance scoring; "
        "not a calibrated failure probability"
    )

    result["ml_method"] = (
        "Isolation Forest unsupervised anomaly detection"
    )

    # 14. Save results
    output_folder = "data/processed"

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    output_file = os.path.join(
        output_folder,
        "risk_rankings.csv"
    )

    result.to_csv(
        output_file,
        index=False
    )

    # 15. Display summary
    print("\n" + "=" * 50)
    print("GRIDSENTINEL AI - ANALYSIS COMPLETED")
    print("=" * 50)

    print("Total candidates:", len(result))

    print(
        "Historical matches:",
        int(result["has_historical_match"].sum())
    )

    print(
        "Unusual patterns:",
        int(
            (result["anomaly_status"] == "UNUSUAL PATTERN").sum()
        )
    )

    print("\nPriority distribution:")
    print(result["risk_level"].value_counts())

    print("\nOutput saved to:", output_file)

    print("=" * 50)

    return result


if __name__ == "__main__":
    build_risk_rankings()
