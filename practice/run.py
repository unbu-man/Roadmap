"""Run the sales report and a rolling forecast comparison with Python 3.9+."""
import csv
import sqlite3
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent


def load_sales(db):
    db.execute("""
        CREATE TABLE sales (
            week INTEGER NOT NULL CHECK (week BETWEEN 1 AND 12),
            product TEXT NOT NULL CHECK (product IN ('Umbrella', 'Bottle')),
            units_sold INTEGER NOT NULL CHECK (units_sold >= 0),
            unit_price_usd INTEGER NOT NULL CHECK (unit_price_usd > 0),
            days_out_of_stock INTEGER NOT NULL CHECK (days_out_of_stock BETWEEN 0 AND 7),
            PRIMARY KEY (week, product)
        )
    """)
    with (HERE / "sales.csv").open(newline="", encoding="utf-8") as source:
        rows = csv.DictReader(source)
        for row in rows:
            db.execute("INSERT INTO sales VALUES (?, ?, ?, ?, ?)", (
                int(row["week"]), row["product"], int(row["units_sold"]),
                int(row["unit_price_usd"]), int(row["days_out_of_stock"])
            ))
    if db.execute("SELECT COUNT(*) FROM sales").fetchone()[0] != 24:
        raise ValueError("Expected one row for each product in weeks 1 to 12")


def evaluate(units):
    """For each test week, use only observations available before it."""
    errors = []
    for i in range(8, 12):
        past = units[:i]
        actual = units[i]
        last = past[-1]
        average = mean(past[-3:])
        print(f"Week {i+1:2}   actual {actual}   last {last}   3-week mean {average:.2f}")
        errors.append((abs(last - actual), abs(average - actual)))
    return tuple(mean(column) for column in zip(*errors))


def main():
    db = sqlite3.connect(":memory:")
    try:
        load_sales(db)
        print("Report for weeks 9 to 12")
        for row in db.execute((HERE / "report.sql").read_text(encoding="utf-8")):
            print(*row, sep=" | ")
        for product in ("Umbrella", "Bottle"):
            print(f"\n{product} sales forecast")
            units = [r[0] for r in db.execute(
                "SELECT units_sold FROM sales WHERE product = ? ORDER BY week",
                (product,)
            )]
            last_error, mean_error = evaluate(units)
            print(f"MAE in units: last week {last_error:.2f}, 3-week mean {mean_error:.2f}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
