"""Funniest One-Line Programmer Horoscope - a make.fun entry by @liu-ruofan.

The program writes a single one-line programmer horoscope (at most 159
characters) to /output/entry.txt, where the competition's gate and judge
read it.

The line is assembled from its two beats - the straight horoscope
forecast and the programmer twist it lands on - so each half can be
sharpened on its own in later rounds.
"""

import os
import sys

FORECAST = "The stars promise you will close an old ticket today: "
TWIST = (
    "the one from 2021 that outlived four project managers, "
    "two rewrites, and everyone who understood it."
)
LINE = FORECAST + TWIST

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def build_line() -> str:
    """Return the horoscope line, checked against the gate's limits."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
