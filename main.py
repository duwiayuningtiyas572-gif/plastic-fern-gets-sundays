"""Write the houseplant line that accuses its owner by schedule."""

import os
from pathlib import Path

PLANT_LINE = (
    "For 11 Sundays you've watered the plastic fern and me only when "
    "guests ask if I'm real."
)


def sunday_accusation() -> str:
    """Return the plant's one resigned sentence."""
    line = " ".join(PLANT_LINE.split())
    if not 1 <= len(line) + 1 <= 160:
        raise ValueError("the plant line must fit the 160-character gate")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(sunday_accusation() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
