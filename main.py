import os

LINE = (
    "When a bug vanishes under the debugger, dump what the failing "
    "run actually saw - every config value, version and input - and "
    "diff it against the passing run before reading any code."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
