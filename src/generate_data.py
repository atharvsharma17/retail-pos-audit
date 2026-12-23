"""Generate raw dirty POS orders and teams reference datasets."""

from pathlib import Path

import numpy as np
import pandas as pd


def generate_data(output_dir: Path = Path("data/raw")) -> None:
    """Create orders_raw.csv and teams_ref.csv in output_dir."""
    output_dir.mkdir(parents=True, exist_ok=True)

    orders = pd.DataFrame(
        {
            "order_id": [1001, 1002, 1003, 1004, 1005, 1005, 1006],
            "customer": ["Alice", "Bob", "Charlie", "David", "Eve", "Eve", "Frank"],
            "age": [25, 30, 35, 28, np.nan, np.nan, 40],
            "qty": [2, 1, 5, 0, 3, 3, 2],
            "unit_price": [500, 1200, 300, 800, 450, 450, np.nan],
            "team_code": ["A", "B", "C", "D", "A", "A", "E"],
            "order_date": [
                "2026-11-01",
                "2026-11-02",
                "2026-11-03",
                "2026-11-03",
                "2026-11-04",
                "2026-11-04",
                "2026-11-05",
            ],
        }
    )

    teams = pd.DataFrame(
        {
            "team": ["A", "B", "C", "D"],
            "region": ["North", "West", "South", "East"],
            "bonus_rate": [0.10, 0.12, 0.08, 0.15],
        }
    )

    orders_path = output_dir / "orders_raw.csv"
    teams_path = output_dir / "teams_ref.csv"

    orders.to_csv(orders_path, index=False)
    teams.to_csv(teams_path, index=False)

    print(f"Created {orders_path} ({len(orders)} rows)")
    print(f"Created {teams_path} ({len(teams)} rows)")


if __name__ == "__main__":
    generate_data()
