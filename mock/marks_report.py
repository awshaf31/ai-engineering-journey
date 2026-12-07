import csv
import sys


def load_rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as file:
        reader = list[csv.DictReader, file]
    return reader


def summarise_marks(rows: list[dict]) -> dict:
    valid = []
    no_valid = []
    for row in rows:
        try:
            valid.append(*row, int(row["mark"]))
        except (ValueError, TypeError):
            continue


def main() -> None:
    try:
        path = load_rows(path)
    except FileNotFoundError:
        sys.exit("File not found")


if __name__ == "__main__":
    main()