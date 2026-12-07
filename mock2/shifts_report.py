import csv
import sys

def load_rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return rows


def summarise_shifts(rows: list[dict]) -> dict:
    good_rows = []
    for row in rows:
        try:
            good_rows.append({**row, "hours": float(row["hours"])})
        except (ValueError, KeyError, TypeError):
            continue
    valid =len(good_rows)
    if valid == 0:
        return {"valid":0, "total": None, "longest": None}
    total = sum(row["hours"] for row in good_rows)
    longest = max(good_rows, key= lambda row: row["hours"])
    return {"valid": valid, "total": total, "longest": longest}


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python shifts_report.py FILE")

    try:
        rows = load_rows(sys.argv[1])
    except FileNotFoundError:
        sys.exit("File not found")
    summary = summarise_shifts(rows)
    valid = summary["valid"]
    if valid == 0:
        sys.exit("No valid shifts")

    total = summary["total"]
    longest = summary["longest"]

    print(f"Rows: {len(rows)}")
    print(f"Valid shifts: {valid}")
    print(f"Total hours: {total:.2f}")
    print(f"Longest: {longest['worker']} {longest['day']} {longest['hours']}")


if __name__ == "__main__":
    main()