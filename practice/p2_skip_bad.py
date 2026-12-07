def skip_bad(rows: list[dict]) -> list[dict]:
    good = []
    for row in rows:
        try:
            good.append({"student": row["student"], "marks": int(row["marks"])})
        except (ValueError, KeyError, TypeError):
            continue
    return good