"""Starter audit script for retail POS orders and team references."""

from pathlib import Path

import pandas as pd


def load_data(raw_dir: Path = Path("data/raw")) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load raw orders and teams reference CSV files."""
    orders = pd.read_csv(raw_dir / "orders_raw.csv")
    teams = pd.read_csv(raw_dir / "teams_ref.csv")
    return orders, teams


def run_audit() -> pd.DataFrame:
    orders, teams = load_data()
    merged = orders.merge(teams, left_on="team_code", right_on="team", how="left")
    merged["revenue"] = merged["qty"] * merged["unit_price"].fillna(0)
    merged["bonus_amount"] = merged["revenue"] * merged["bonus_rate"].fillna(0)
    print("Team revenue:\n", merged.groupby("team_code")["revenue"].sum())
    return merged


if __name__ == "__main__":
    run_audit()
