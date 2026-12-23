"""Starter audit script for retail POS orders and team references."""

from pathlib import Path

import pandas as pd


def load_data(raw_dir: Path = Path("data/raw")) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load raw orders and teams reference CSV files."""
    orders = pd.read_csv(raw_dir / "orders_raw.csv")
    teams = pd.read_csv(raw_dir / "teams_ref.csv")
    return orders, teams


def run_audit() -> None:
    """Run the POS order audit pipeline."""
    orders, teams = load_data()
    print(f"Loaded {len(orders)} orders and {len(teams)} teams.")
    # TODO: Implement data cleaning, revenue calculation, and team merge/audit logic.


if __name__ == "__main__":
    run_audit()
