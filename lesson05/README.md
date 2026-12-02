# Lesson 05: Orders report

- This program reads a CSV file of orders, splits the rows into good and bad rows, prints a summary, and saves the bad rows to `bad_rows.csv`.

## Run the program

```bash
python orders_report.py orders.csv
```

## Run the tests

```bash
pytest -v
```

- `-v` shows the name of each test.

## The limits

- only `quantity` and `price` are checked; bad rows have no reason; the sample data in `orders.csv` is **simulated** (not from a real shop)

- Each run **replaces** `bad_rows.csv` (mode "w")

- A real limit is if every row is bad, `by_customer` is empty. Then the program stops with an erro  (`ValueError: max() iterable argument is empty`), instead of printing a clear message.

### Example Output:

```text
Rows: 8
Good rows: 6
Bad rows: 2
Total revenue: 7184.50
Top customer: Nimal (3627.50)
Saved 2 bad rows to bad_rows.csv
```
