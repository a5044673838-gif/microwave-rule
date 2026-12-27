#!/usr/bin/env python3
"""Print one ultra-polite rule for the shared office microwave."""

from pathlib import Path

ENTRY = (
    "Please cover your food, wipe your splatter, and rescue it before "
    "the beep — this microwave is shared, your curry's perfume shouldn't be."
)


def main() -> None:
    assert len(ENTRY) <= 160, len(ENTRY)
    out = Path("output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        root_out = Path("/output/entry.txt")
        root_out.parent.mkdir(parents=True, exist_ok=True)
        root_out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
