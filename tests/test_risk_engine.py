
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from risk_engine import build_risk_rankings


def test_risk_engine_returns_dataframe():
    result = build_risk_rankings()
    assert isinstance(result, pd.DataFrame)


def test_risk_engine_returns_329_candidates():
    result = build_risk_rankings()
    assert len(result) == 329


def test_risk_ranks_are_unique():
    result = build_risk_rankings()
    assert result["risk_rank"].is_unique


def test_risk_scores_are_not_missing():
    result = build_risk_rankings()
    assert result["risk_score"].notna().all()


def test_priority_groups_are_valid():
    result = build_risk_rankings()
    valid_groups = {"HIGH", "MEDIUM", "LOW", "REVIEW"}
    assert set(result["risk_level"].astype(str)).issubset(valid_groups)


def test_recommendations_are_available():
    result = build_risk_rankings()
    assert result["recommendation"].notna().all()
