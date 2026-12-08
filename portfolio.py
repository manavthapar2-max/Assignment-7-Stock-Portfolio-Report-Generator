import csv
import requests

def read_portfolio(source):
    holdings = []

    with open(source, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            holdings.append({
                "symbol": row["symbol"],
                "units": float(row["units"]),
                "cost": float(row["cost"]),
            })

    return holdings


def get_stock_price(symbol, api_key):
    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": api_key,
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()
    if "Note" in data or "Information" in data:
        raise RuntimeError("API limit or access restriction.")

    quote = data.get("Global Quote", {})

    if "05. price" not in quote:
        return None

    return float(quote["05. price"])

def calculate_performance(units, cost, latest_price):
    book_value = units * cost
    market_value = units * latest_price
    gain_loss = market_value - book_value

    change = gain_loss / book_value if book_value != 0 else 0.0

    return {
        "book_value": book_value,
        "market_value": market_value,
        "gain_loss": gain_loss,
        "change": change,
    }