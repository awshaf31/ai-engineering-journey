import csv


def load_rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as file:
        reader = list(csv.DictReader(file))
    return reader