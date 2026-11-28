def write_names(path: str, names: list[str]) -> None:
    """Write one name per line using "w"."""
    with open(path, "w", encoding="utf-8") as file:
        for name in names:
            file.write(f"{name}\n")


def main() -> None:
    write_names("names.txt", ["Ana", "Ben"])


if __name__ == "__main__":
    main()
        

