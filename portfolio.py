import csv
import requests


def read_portfolio(source):
    holdings = []

    with open(source, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            holdings.append({
                "symbol": row["symbol"],
                "units": float(row["units"]),
                "cost": float(row["cost"])
            })

    return holdings

def get_latest_price(symbol, api_key):
    url = "https://www.alphavantage.co/query"

    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": api_key
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    quote = data.get("Global Quote", {})
    price = quote.get("05. price")

    if price is None:
        return None

    return float(price)


def calculate_portfolio(holding, latest_price):
    units = holding["units"]
    cost = holding["cost"]

    book_value = units * cost
    market_value = units * latest_price
    gain_loss = market_value - book_value

    change = gain_loss / book_value if book_value != 0 else 0.0

    return {
        "symbol": holding["symbol"],
        "units": units,
        "cost": cost,
        "latest_price": latest_price,
        "book_value": book_value,
        "market_value": market_value,
        "gain_loss": gain_loss,
        "change": change
    }
    