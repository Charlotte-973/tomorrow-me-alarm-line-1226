#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes the single line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""
import os

# The bargain only a half-asleep person makes: real snooze math (the button
# buys nine minutes, not five), a debt dumped on tomorrow-me, and the quiet
# admission that he never agreed to any of it.
LINE = (
    "Snooze me twice — eighteen minutes — and tomorrow-me gets up at five, "
    "works out, and forgives us both. He's lying, but let him."
)

assert 1 <= len(LINE) <= 160 and "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
