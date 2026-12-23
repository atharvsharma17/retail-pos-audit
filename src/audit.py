"""Starter audit script for retail POS orders and team references."""

from pathlib import Path

import pandas as pd


def load_data(raw_dir: Path = Path("data/raw")) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load raw orders and teams reference CSV files."""
    orders = pd.read_csv(raw_dir / "orders_raw.csv")
    teams = pd.read_csv(raw_dir / "teams_ref.csv")
    return orders, teams


def run_audit() -> pd.DataFrame:
def run_audit() -> pd.DataFrame:
    orders, teams = load_data()
    merged = orders.merge(teams, left_on="team_code", right_on="team", how="left")
    merged["revenue"] = merged["qty"] * merged["unit_price"].fillna(0)
    merged["bonus_amount"] = merged["revenue"] * merged["bonus_rate"].fillna(0)
    print("Team revenue:\n", merged.groupby("team_code")["revenue"].sum())
    return merged

    # 1. Remove duplicate order_id rows (keep first occurrence)
    orders = orders.drop_duplicates(subset=["order_id"], keep="first").copy()

    # 2. Handle missing values explicitly
    orders["age"] = orders["age"].fillna(orders["age"].median())
    orders["unit_price"] = orders["unit_price"].fillna(0)

    # 3. Compute revenue
    orders["revenue"] = orders["qty"] * orders["unit_price"]

    # 4. Left-merge teams and drop duplicate join key
    merged = orders.merge(teams, left_on="team_code", right_on="team", how="left")
    merged = merged.drop(columns=["team"])

    # 5. Quick audit checks
    print("Shape:", merged.shape)
    print("Columns:", list(merged.columns))
    print("Nulls:\n", merged.isnull().sum())

    return merged



if __name__ == "__main__":
    run_audit()
