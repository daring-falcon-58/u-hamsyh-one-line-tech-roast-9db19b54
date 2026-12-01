#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

The entry is one line, a pointed roast of a gadget, and nothing else:

    My fitness tracker congratulated me for 10,000 steps — I was driving.

The joke: a fitness tracker exists to praise real effort. It congratulates
the wearer for 10,000 steps — then the last word, "driving", reframes the
whole praise: the steps were never taken, the tracker just could not tell a
car from a walk. The roast lands on the technology (a sensor that mistakes
motion for exercise), never on a person, and every word earns its place.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 160
characters, not only white space. The line is 69 characters / 71 bytes,
one line, no trailing newline, so the file holds exactly the line.

Deterministic: no input, no network, no randomness, no secrets, no model.
Writes the exact line to /output/entry.txt and to stdout.
"""

import os
import sys

LINE = "My fitness tracker congratulated me for 10,000 steps — I was driving."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = LINE
    # Gate self-check (mirrors the sealed scorer): UTF-8, 1..160 chars,
    # not only whitespace, single line.
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1..160"
    assert text.strip(), "line is blank"
    assert "\n" not in text and "\r" not in text, "line must be single-line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Revision-pass verification: re-read the file and prove the bytes on
    # disk are exactly the line, byte for byte. Any mismatch is a hard
    # failure, so a bad write can never silently reach the judge.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        sys.stderr.write(
            f"VERIFY FAIL: {OUTPUT_PATH} is {len(on_disk)} bytes, "
            f"expected {len(expected)} bytes\n"
        )
        return 1
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
