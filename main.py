"""Generate the one-line ramen recipe submission."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Steep 5g kombu in 500ml 60C water 20m, remove before boiling, "
    "add 15g bonito 2m (8x umami), strain over 25ml soy and 10ml lard, "
    "add 120g thin ramen boiled 90s, 6m egg, seared pork, nori, scallions."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 200, f"Invalid length: {len(ENTRY_TEXT)}"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "Must be one line"
    assert all(32 <= ord(ch) <= 126 for ch in ENTRY_TEXT), "Must be printable ASCII"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
