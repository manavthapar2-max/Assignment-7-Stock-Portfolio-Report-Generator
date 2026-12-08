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