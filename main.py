#!/usr/bin/env python3
"""Entry for the make.fun bounty "One-Line Cheeseburger Recipe".

Writes a one-line classic cheeseburger recipe, at most 160 characters, to /output/entry.txt.
Offline, deterministic, stdlib only. The program checks its own line
against the bounty gate before writing, then reads it back.
"""

import hashlib
import os
import sys

LINE = 'Toasted bun, smashed beef patty salted on the grill, American cheese melted over diced onion, pickles, ketchup, mustard, wrapped tight and eaten hot.'
MAX_CHARS = 160
NEEDLES = ['bun', 'cheese', 'pickles']


def check(line):
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, gate is {MAX_CHARS}"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "recipe must be one line"
    assert line.count(",") >= 4, "recipe should list several components"
    assert line.lower() == line or line[0].isupper(), "recipe casing looks wrong"
    for needle in NEEDLES:
        assert needle in line, f"missing required detail: {needle}"


def main():
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        assert fh.read() == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
