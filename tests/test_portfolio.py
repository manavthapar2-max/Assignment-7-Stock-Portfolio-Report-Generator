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
def test_get_stock_price(requests_mock):
    from portfolio import get_stock_price

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={
            "Global Quote": {
                "01. symbol": "AAPL",
                "05. price": "204.29",
            }
        },
    )

    price = get_stock_price("AAPL", "test_key")

    assert price == 204.29

def test_calculate_performance():
    import pytest
    from portfolio import calculate_performance

    result = calculate_performance(10, 150.00, 200.00)

    assert result["book_value"] == 1500.00
    assert result["market_value"] == 2000.00
    assert result["gain_loss"] == 500.00
    assert result["change"] == pytest.approx(1 / 3)

def test_invalid_stock_symbol(requests_mock):
    from portfolio import get_stock_price

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={"Global Quote": {}},
    )

    result = get_stock_price("INVALID", "test_key")

    assert result is None

def test_api_rate_limit(requests_mock):
    import pytest
    from portfolio import get_stock_price

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={"Note": "API rate limit reached."},
    )

    with pytest.raises(RuntimeError, match="API"):
        get_stock_price("AAPL", "test_key")