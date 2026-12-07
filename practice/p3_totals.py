def total(good: list[dict]) -> dict:
    if not good:
        raise ValueError("No items")
    
    total = {}
    for row in good:
        value = row["marks"]
        total[row["student"]] = total.get(row["student"], 0) + value
    return {"total": total}