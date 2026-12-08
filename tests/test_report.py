def test_generate_report(requests_mock, capsys):
    from report import generate_report

    url = "https://www.alphavantage.co/query"

    requests_mock.get(
        url + "?symbol=INVALID",
        json={"Global Quote": {}},
    )

    requests_mock.get(
        url + "?symbol=AAPL",
        json={"Global Quote": {"05. price": "200.00"}},
    )

    holdings = [
        {"symbol": "INVALID", "units": 5, "cost": 100.00},
        {"symbol": "AAPL", "units": 10, "cost": 150.00},
    ]

    result = generate_report(holdings, "test_key")

    assert len(result) == 1
    assert result[0]["symbol"] == "AAPL"
    assert result[0]["latest_price"] == 200.00
    assert result[0]["book_value"] == 1500.00
    assert result[0]["market_value"] == 2000.00
    assert result[0]["gain_loss"] == 500.00

    assert "INVALID" in capsys.readouterr().out
