"""Funniest one-line late excuse: writes one line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my houseplant staged a silent protest on the "
    "stairs, and I had to negotiate with a fern."
)


def validate(line: str) -> None:
    """Gate checks: one sentence, 1-160 chars, fern negotiation intact."""
    assert 1 <= len(line) <= 160, len(line)
    assert "houseplant" in line and "silent protest" in line
    assert "negotiate with a fern" in line
    assert "\n" not in line and line.strip() == line
    assert line.startswith("Sorry I'm late") and line.endswith("fern.")
    assert line.count(".") == 1 and len(line.split()) >= 15


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
