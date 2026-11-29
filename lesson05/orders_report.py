import csv


def load_rows(path: str) -> list[dict]:
    """Read the CSV file. Return a list of dictionaries."""
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))