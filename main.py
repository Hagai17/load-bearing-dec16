"""Load-Bearing Excuse — one-line entry generator.

Writes the single approved excuse line to /output/entry.txt.
The line is deliberately load-bearing: a temporary stopgap became
the contract customers integrated against, so removing it now
would break them.
"""

import os

# The one line that has to carry the whole excuse.
EXCUSE_LINE = (
    "I shipped it as a stopgap until the vendor fixed their API, "
    "but customers integrated against its quirks — removing it now "
    "breaks them, because the bug became the contract."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LINE_LENGTH = 1
MAX_LINE_LENGTH = 200


def validate_line(line: str) -> str:
    """Return the line unchanged, asserting it fits the 1–200 limit."""
    assert MIN_LINE_LENGTH <= len(line) <= MAX_LINE_LENGTH, (
        f"excuse line must be {MIN_LINE_LENGTH}-{MAX_LINE_LENGTH} "
        f"characters, got {len(line)}"
    )
    assert "\n" not in line, "excuse must stay on a single line"
    return line


def main() -> None:
    """Validate the excuse line and write it to the output file.

    No trailing newline: the output file is exactly the one line.
    """
    line = validate_line(EXCUSE_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
