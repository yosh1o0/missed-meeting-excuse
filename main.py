"""Print the missed-meeting excuse entry."""

import os
from pathlib import Path

ENTRY_TEXT = 'I prepared so thoroughly that I rehearsed it mentally, declared victory, and never showed up to the actual meeting.'

assert len(ENTRY_TEXT.split()) <= 20
assert len(ENTRY_TEXT) <= 150


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
