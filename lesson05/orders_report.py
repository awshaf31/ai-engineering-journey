import csv
import sys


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


def get_path(argv: list[str]) -> str:
    """Return the path from the command line."""
    if len(argv) < 2:
        raise ValueError("Too few arguments")
    if len(argv) > 2:
        raise ValueError("Too many arguments")
    return argv[1]


def save_rows(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    """Write rows to a CSV file with a header."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    try:
        path = get_path(sys.argv)
    except ValueError as error:
        sys.exit(str(error))
    try:
        rows = load_rows(path)
    except FileNotFoundError:
        sys.exit("File not found")

    good, bad = split_rows(rows)

    print(f"Rows: {len(rows)}")
    print(f"Good rows: {len(good)}")
    print(f"Bad rows: {len(bad)}")

    summary = summarise(good)
    print(f"Total revenue: {summary['revenue']:.2f}")
    by_customer = summary.get("by_customer")

    top = max(by_customer, key=by_customer.get)
    print(f"Top customer: {top} ({by_customer[top]:.2f})")

    save_rows("bad_rows.csv", bad, ["order_id", "customer", "item", "quantity", "price"])
    print(f"Saved {len(bad)} bad rows to bad_rows.csv")


if __name__ == "__main__":
    main()