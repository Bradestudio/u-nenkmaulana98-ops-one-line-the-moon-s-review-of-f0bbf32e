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


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
