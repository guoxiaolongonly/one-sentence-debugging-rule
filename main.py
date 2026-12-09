import os

def rule_line():
    """The heisenbug rule: compare environments before reading code."""
    parts = [
        "When a bug vanishes under the debugger, dump what the failing",
        "run actually saw - every config value, version and input - and",
        "diff it against the passing run before reading any code.",
    ]
    return " ".join(parts)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(rule_line())


if __name__ == "__main__":
    main()
