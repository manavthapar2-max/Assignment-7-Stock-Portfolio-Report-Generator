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

def test_write_report(tmp_path):
    import csv
    from report import write_report

    target = tmp_path / "report.csv"

    rows = [
        {
            "symbol": "AAPL",
            "units": 10,
            "cost": 150.00,
            "latest_price": 200.00,
            "book_value": 1500.00,
            "market_value": 2000.00,
            "gain_loss": 500.00,
            "change": 1 / 3,
        }
    ]

    write_report(target, rows)

    assert target.exists()

    with open(target, encoding="utf-8") as file:
        reader = csv.DictReader(file)
        result = list(reader)

    assert len(result) == 1
    assert result[0]["symbol"] == "AAPL"
    assert float(result[0]["market_value"]) == 2000.00
    assert float(result[0]["gain_loss"]) == 500.00

def test_main(tmp_path, requests_mock, monkeypatch):
    from report import main

    source = tmp_path / "portfolio.csv"
    target = tmp_path / "report.csv"

    source.write_text(
        "symbol,units,cost\nAAPL,10,150.00\n",
        encoding="utf-8",
    )

    monkeypatch.setenv("ALPHA_VANTAGE_API_KEY", "test_key")

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={"Global Quote": {"05. price": "200.00"}},
    )

    main([
        "--source", str(source),
        "--target", str(target),
    ])

    assert target.exists()
    assert "AAPL" in target.read_text(encoding="utf-8")