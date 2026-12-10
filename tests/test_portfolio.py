from portfolio import read_portfolio


def test_read_portfolio(tmp_path):
    source = tmp_path / "portfolio.csv"
    source.write_text("symbol,units,cost\nAAPL,10,150\n")

    result = read_portfolio(source)

    assert result == [
        {"symbol": "AAPL", "units": 10, "cost": 150.0}
    ]


def test_get_latest_price(requests_mock):
    from portfolio import get_latest_price

    requests_mock.get(
        "https://www.alphavantage.co/query",
        json={
            "Global Quote": {
                "01. symbol": "AAPL",
                "05. price": "204.29"
            }
        }
    )

    assert get_latest_price("AAPL", "test_key") == 204.29


def test_calculate_portfolio():
    from portfolio import calculate_portfolio

    holding = {
        "symbol": "AAPL",
        "units": 10,
        "cost": 100.0
    }

    result = calculate_portfolio(holding, 150.0)

    assert result["book_value"] == 1000.0
    assert result["market_value"] == 1500.0
    assert result["gain_loss"] == 500.0
    assert result["change"] == 0.5