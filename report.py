import argparse
import csv
import os

from portfolio import calculate_performance, get_stock_price
from portfolio import read_portfolio

def generate_report(holdings, api_key):
    rows = []

    for holding in holdings:
        symbol = holding["symbol"]
        units = holding["units"]
        cost = holding["cost"]

        latest_price = get_stock_price(symbol, api_key)

        if latest_price is None:
            print(f"Warning: No stock price found for {symbol}.")
            continue

        performance = calculate_performance(
            units, cost, latest_price
        )

        row = {
            "symbol": symbol,
            "units": units,
            "cost": cost,
            "latest_price": latest_price,
        }

        row.update(performance)
        rows.append(row)

    return rows

def write_report(target, rows):
    fieldnames = [
        "symbol",
        "units",
        "cost",
        "latest_price",
        "book_value",
        "market_value",
        "gain_loss",
        "change",
    ]

    with open(target, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a stock portfolio report."
    )

    parser.add_argument("--source", required=True)
    parser.add_argument("--target", required=True)

    args = parser.parse_args(argv)

    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

    if not api_key:
        parser.error("ALPHA_VANTAGE_API_KEY is not set.")

    holdings = read_portfolio(args.source)
    rows = generate_report(holdings, api_key)
    write_report(args.target, rows)

    print(f"Report saved to {args.target}")


if __name__ == "__main__":
    main()