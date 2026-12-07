import csv
import sys


def load_rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return rows


def summarise_orders(rows: list[dict]) -> dict:
    good = []
    for row in rows:
        try:
            good.append({**row, "qty": int(row["qty"]), "price": float(row["price"])})
        except (ValueError, KeyError, TypeError):
            continue
    valid = len(good)
    if valid == 0:
        return {"valid": 0, "revenue": 0.0, "top": None}
    revenue = sum(row["qty"] * row["price"] for row in good)
    top = max(good, key=lambda row: row["qty"] * row["price"])
    return {"valid": valid, "revenue": revenue, "top": top}


def main() -> None:

    if len(sys.argv) != 2:
        sys.exit("Usage: python orders_report.py FILE")
    try:
        rows = load_rows(sys.argv[1])
    except FileNotFoundError:
        sys.exit("File not found")
    summary = summarise_orders(rows)
    valid = summary["valid"]

    if valid == 0:
        sys.exit("No valid orders")

    revenue = summary["revenue"]
    top = summary["top"]

    print(f"Rows: {len(rows)}")
    print(f"Valid orders: {valid}")
    print(f"Revenue: {revenue:.2f}")
    print(f"Top: {top['item']} {top['qty']} x {top['price']:.2f}")


if __name__ == "__main__":
    main()