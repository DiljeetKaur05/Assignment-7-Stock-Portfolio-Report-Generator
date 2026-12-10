from portfolio import read_portfolio


def test_read_portfolio(tmp_path):
    source = tmp_path / "portfolio.csv"
    source.write_text("symbol,units,cost\nAAPL,10,150\n")

    result = read_portfolio(source)

    assert result == [
        {"symbol": "AAPL", "units": 10, "cost": 150.0}
    ]
