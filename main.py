"""Load-Bearing Excuse: The One-Line Contest entry.

Writes the one-line excuse to /output/entry.txt (gate: UTF-8, 1-200 chars).
"""

import os

LINE = (
    "I shipped it as a stopgap until the vendor fixed their API, but "
    "customers integrated against its quirks — removing it now breaks "
    "them, because the bug became the contract."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
