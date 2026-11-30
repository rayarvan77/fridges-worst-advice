"""Your Fridge's Worst Advice — make.fun entry.

One line of terrible advice a smart fridge gives its owner, delivered
with total sincerity. Written to /output/entry.txt, same bytes each run.
"""
import os

LINE = (
    "The yogurt expired three weeks ago, but honestly, at this point "
    "it is basically cheese. Eat it and save the planet."
)
LIMIT = 280


def validate(line: str) -> None:
    checks = [
        (bool(line), "line must not be empty"),
        (line == line.strip(), "no leading or trailing whitespace"),
        ("\n" not in line and "\r" not in line, "exactly one line"),
        (1 <= len(line) <= LIMIT, f"must be 1-{LIMIT} characters"),
        (all(ord(c) >= 32 for c in line), "no control characters"),
        ("  " not in line, "no double spaces"),
        ("yogurt" in line, "the advice needs its expired yogurt"),
        ("cheese" in line, "the fridge needs its terrible logic"),
        ("save the planet" in line, "the fridge needs its earnest excuse"),
    ]
    for ok, msg in checks:
        if not ok:
            raise ValueError(msg)


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
