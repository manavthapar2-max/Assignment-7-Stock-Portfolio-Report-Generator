from portfolio import read_portfolio


def test_read_portfolio(tmp_path):
    source = tmp_path / "portfolio.csv"

    source.write_text(
        "symbol,units,cost\n"
        "AAPL,10,150.00\n"
        "MSFT,5,200.00\n",
        encoding="utf-8",
    )

    result = read_portfolio(source)

    assert result == [
        {"symbol": "AAPL", "units": 10, "cost": 150.00},
        {"symbol": "MSFT", "units": 5, "cost": 200.00},
    ]
