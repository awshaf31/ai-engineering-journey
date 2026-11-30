import csv


def load_rows(path: str) -> list[dict]:
    """Read the CSV file. Return a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def split_rows(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Return (good, bad). Good rows have quantity as int and price as float."""
    good = []
    bad = []
    for row in rows:
        try:
            good.append({**row, "quantity": int(row["quantity"]), "price": float(row["price"])})
        except (ValueError, KeyError, TypeError):
            bad.append(row)
    return good, bad


def summarise(good: list[dict]) -> dict:
    """Return a dictionary with total revenue and revenue by customer."""
    revenue = 0
    by_customer = {}
    for row in good:
        money = row["quantity"] * row["price"]
        revenue += money
        by_customer[row["customer"]] = by_customer.get(row["customer"], 0) + money
    return {"revenue": revenue, "by_customer": by_customer}


def main() -> None:
    rows = load_rows("orders.csv")
    good, bad = split_rows(rows)
    print(len(good), len(bad))


if __name__ == "__main__":
    main()