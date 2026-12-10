import csv
from portfolio import (
    read_portfolio,
    get_latest_price,
    calculate_portfolio
)


def write_report(target, rows):
    fields = [
        "symbol",
        "units",
        "cost",
        "latest_price",
        "book_value",
        "market_value",
        "gain_loss",
        "change"
    ]

    with open(target, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def generate_report(source, target, api_key):
    holdings = read_portfolio(source)
    rows = []

    for holding in holdings:
        symbol = holding["symbol"]
        latest_price = get_latest_price(symbol, api_key)

        if latest_price is None:
            print(f"Warning: Stock price unavailable for {symbol}")
            continue

        result = calculate_portfolio(holding, latest_price)
        rows.append(result)

    write_report(target, rows)