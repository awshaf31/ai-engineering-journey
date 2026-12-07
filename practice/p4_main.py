import sys

from p1_load_rows import load_rows
from p2_skip_bad import skip_bad

def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python marks_report.py FILE")
    try:
        rows = load_rows(sys.argv[1])
    except FileNotFoundError:
        sys.exit("File not found")
    total = skip_bad(rows)
    print(f"Total: {total}")

if __name__ == "__main__":
    main()