"""Entry program for 'Museum of the Year 3000'.

The whole entry is one line, under 200 characters: the museum label a
museum in the year 3000 puts beside an ordinary object from today. The
joke is future curators solemnly misreading a parking meter — humans
feeding coins to a pole to rent ten minutes of street, and nobody
remembering why the pole kept the money.
"""

import sys
from pathlib import Path

LINE = "Parking meter, 2025: humans fed coins to this pole to rent ten minutes of street. Archaeologists still debate why the pole kept the money."
# A museum label that treats a parking meter as a mysterious ritual object, with the curators baffled by the economics.
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, over the 25-word limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main(sys.argv)
