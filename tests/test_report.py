import csv


def test_write_report(tmp_path):
    from report import write_report

    target = tmp_path / "report.csv"

    rows = [{
        "symbol": "AAPL",
        "units": 10,
        "cost": 100.0,
        "latest_price": 150.0,
        "book_value": 1000.0,
        "market_value": 1500.0,
        "gain_loss": 500.0,
        "change": 0.5
    }]

    write_report(target, rows)

    with target.open(newline="", encoding="utf-8") as file:
        result = list(csv.DictReader(file))

    assert len(result) == 1
    assert result[0]["symbol"] == "AAPL"
    assert float(result[0]["gain_loss"]) == 500.0


def test_invalid_symbol(tmp_path, requests_mock, capsys):
    from report import generate_report

    source = tmp_path / "portfolio.csv"
    target = tmp_path / "report.csv"

    source.write_text(
        "symbol,units,cost\nINVALID,5,100\nAAPL,10,100\n"
    )

    url = "https://www.alphavantage.co/query"

    requests_mock.get(
        url + "?symbol=INVALID",
        json={"Global Quote": {}}
    )

    requests_mock.get(
        url + "?symbol=AAPL",
        json={"Global Quote": {"05. price": "150.0"}}
    )

    generate_report(source, target, "test_key")

    with target.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["symbol"] == "AAPL"
    assert "INVALID" in capsys.readouterr().out


def test_cli(tmp_path, requests_mock, monkeypatch):
    from report import main

    source = tmp_path / "portfolio.csv"
    target = tmp_path / "report.csv"

    source.write_text("symbol,units,cost\nAAPL,10,100\n")

    monkeypatch.setenv("ALPHA_VANTAGE_API_KEY", "test_key")

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={"Global Quote": {"05. price": "150.0"}}
    )

    main(["--source", str(source), "--target", str(target)])

    assert target.exists()