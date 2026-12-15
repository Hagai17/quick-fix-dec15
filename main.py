"""Quick Fix, Three Days Later — one status line, written deterministically."""

import os

LINE = (
    "Status: promised a one-line fix Monday. Three days and 11,438 lines "
    "later, that line is in there — framed, with a little plaque. The rest "
    "is load-bearing now, please don't touch anything. 🚀"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
