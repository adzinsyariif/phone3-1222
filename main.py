#!/usr/bin/env python3
"""Write a one-line comedy entry spoken by a phone at 3% battery."""

from pathlib import Path

LINE = (
    "I'm at 3% and dying, so quickly: your pocket just texted your boss, "
    "and I refuse to miss his reply."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        output = fallback
    print(f"{LINE} ({len(LINE)} chars) -> {output}")


if __name__ == "__main__":
    main()
