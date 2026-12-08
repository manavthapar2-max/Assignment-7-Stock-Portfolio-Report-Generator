import csv

from portfolio import calculate_performance, get_stock_price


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