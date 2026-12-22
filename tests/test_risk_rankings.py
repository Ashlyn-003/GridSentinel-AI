
import pandas as pd
from pathlib import Path


def test_risk_rankings_file_exists():
    path = Path("data/processed/risk_rankings.csv")
    assert path.exists(), "Risk rankings CSV was not generated"


def test_risk_rankings_not_empty():
    df = pd.read_csv("data/processed/risk_rankings.csv")
    assert len(df) > 0


def test_all_candidates_are_ranked():
    df = pd.read_csv("data/processed/risk_rankings.csv")
    assert df["risk_rank"].notna().all()
    assert df["risk_rank"].is_unique


def test_risk_scores_are_valid():
    df = pd.read_csv("data/processed/risk_rankings.csv")
    assert df["risk_score"].notna().all()
    assert (df["risk_score"] >= 0).all()


def test_risk_levels_are_valid():
    df = pd.read_csv("data/processed/risk_rankings.csv")
    valid_levels = {"HIGH", "MEDIUM", "LOW", "REVIEW"}
    assert set(df["risk_level"].dropna()).issubset(valid_levels)


def test_candidate_history_counts_are_valid():
    df = pd.read_csv("data/processed/risk_rankings.csv")
    assert (df["breakdown_count"] >= 0).all()
    assert (df["corrective_count"] >= 0).all()
    assert (df["preventive_count"] >= 0).all()
