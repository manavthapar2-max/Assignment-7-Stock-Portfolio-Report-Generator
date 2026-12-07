import csv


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