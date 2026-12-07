def best_scores(entries: list[dict]) -> dict[str, float]:
    if not entries:
        raise ValueError("No scores")

    highest = {}
    for row in entries:
        try:
            student = row["student"]
            score = float(row["score"])
        except (ValueError, KeyError, TypeError):
            continue
        if student not in highest or score > highest[student]:
            highest[student] = score
    return highest


def main() -> None:
    result = best_scores([
    {"student": "sam", "score": "70"},
    {"student": "sam", "score": "85.5"},
    {"student": "lee", "score": "x"},
])
    print(result)

if __name__ == "__main__":
    main()