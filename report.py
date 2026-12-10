import csv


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