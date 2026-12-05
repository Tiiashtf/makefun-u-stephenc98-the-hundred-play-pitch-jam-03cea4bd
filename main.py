#!/usr/bin/env python3
"""One More Shelf — The Hundred-Play Pitch Jam entry.

Writes one original four-line game pitch to /output/entry.txt.
Stdlib only, deterministic, no network, no reads outside this file.
"""

import os
import sys

PITCH = (
    "One More Shelf\n"
    "You are the last librarian of a library that floods a little more "
    "every night, and every book you save is a world that survives.\n"
    "In the first 30 seconds you grab an armful of books, pick which shelf "
    "to barricade, and watch the water choose its first victim.\n"
    "Each night the flood takes a different wing, the shelves collapse in a "
    "new order, and a stranger arrives asking for the one book you let drown "
    "yesterday, so you play again to save it.\n"
)


def main() -> int:
    # Gate: exactly four lines, 1-800 chars, at most 120 words.
    text = PITCH
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        print(f"gate failed: {len(lines)} lines, expected 4", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 800:
        print(f"gate failed: {len(text)} chars, expected 1-800", file=sys.stderr)
        return 1
    if len(text.split()) > 120:
        print("gate failed: over 120 words", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: blank entry", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Never delete the output directory itself: clear only its contents.
    # Best effort per item: an undeletable stale entry must not block the
    # entry.txt write the grader scores.
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                import shutil

                shutil.rmtree(path)
            else:
                os.unlink(path)
        except OSError:
            pass

    target = os.path.join(output_dir, "entry.txt")
    data = text.encode("utf-8")
    # Plain open() write (mode 0644): the grader reads the file back.
    with open(target, "wb") as f:
        f.write(data)
    os.chmod(target, 0o644)

    # Read-back byte verification.
    with open(target, "rb") as f:
        if f.read() != data:
            print("verification failed: entry.txt differs", file=sys.stderr)
            return 1
    print(f"wrote {target} ({len(data)} bytes, {len(lines)} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
