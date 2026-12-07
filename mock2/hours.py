def main() -> None:
    result = total_hours([
        {"worker": "sam", "hours": "2.5"},
        {"worker": "sam", "hours": "1.5"},
        {"worker": "lee", "hours": "x"},
    ])
    print(result)


def total_hours(entries: list[dict]) -> dict[str, float]:
    if not entries:
        raise ValueError("No entries")
    worker_total_hours = {}
    for row in entries:
        try:
            worker = row["worker"]
            hours = float(row["hours"])
        except (ValueError, TypeError, KeyError):
            continue

        worker_total_hours[worker] = worker_total_hours.get(worker, 0) + hours
    return worker_total_hours


if __name__ == "__main__":
    main()