"""One Line: The Moon's Review of Earth.

Writes a single line (max 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

Stdlib only. No network, no file reads, no local-module imports.
"""

LINE = (
    "I spent four billion years pulling your tides, and your thanks "
    "was to invent streetlights and stop looking up."
)


def validate_line(line: str) -> str:
    """One line only: 1-140 chars, no surrounding whitespace, no newline."""
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars"
    assert line.strip() == line and "\n" not in line
    return line


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate_line(LINE))


if __name__ == "__main__":
    main()
