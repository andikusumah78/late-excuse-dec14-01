"""Funniest one-line late excuse: writes one line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 my houseplant staged a silent protest on the "
    "stairs, and I had to negotiate with a fern."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "houseplant" in LINE and "silent protest" in LINE
    assert "negotiate with a fern" in LINE
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.startswith("Sorry I'm late") and LINE.endswith("fern.")
    assert LINE.count(".") == 1 and len(LINE.split()) >= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
