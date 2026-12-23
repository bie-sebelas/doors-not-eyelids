"""Doors, Not Eyelids.

The elevator explains itself in first person: it stopped between
floors 21 and 22 at 8:14 to dodge Richard on 23, whose daily
brass-mirror flossing (mint string flicked at the buttons) it can
no longer watch. The twist lands in the final clause - an elevator
has doors, not eyelids, so it cannot look away.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between 21 and 22 at 8:14 to dodge Richard on 23, "
    "who flosses in my brass mirror and flicks mint string at my "
    "buttons; I have doors, not eyelids."
)


def main() -> None:
    # Bounty cap is 160 characters, exactly one line, no quotes
    # around the whole line and no padding to trim.
    assert 120 <= len(LINE) <= 160, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert not (LINE.startswith('"') and LINE.endswith('"')), "no outer quotes"
    assert "Richard" in LINE and "8:14" in LINE, "name and exact time required"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
