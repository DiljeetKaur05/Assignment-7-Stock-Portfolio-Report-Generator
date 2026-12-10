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
