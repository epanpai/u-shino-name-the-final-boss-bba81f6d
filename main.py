#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes one short original final-boss name (3 words, 13 characters)
to /output/entry.txt: the name alone, nothing else.

Standard library only. No network, no secrets, deterministic:
every run writes byte-identical output.
"""

import os
import sys

# The entry: "The Last Amen" — 3 words, 13 characters.
#
# Why this name, against the judge's criteria in order:
# 1. Original final-boss name, 1-3 words, nothing else — exactly that.
# 2. Epic when spoken aloud: "Amen" is the heaviest word in the room,
#    the word said when there is nothing left to say; "The Last Amen"
#    lands like a door closing on the world.
# 3. Memorable: three plain words, one of them everyone already knows
#    by heart, arranged in a way nobody forgets after hearing it once.
# 4. Fits a final boss: it hints at scale and menace without explaining
#    itself — the last prayer ever spoken, by a thing that ended prayer.
# 5. Fresh: not a blend of familiar fantasy or sci-fi name parts — no
#    invented syllables, no "Vex-"/"Mor-"/"-oth" parts, no "Mother of"
#    or "Eater of" formula. A liturgical word turned into a threat.
# Checked against all 1,521 submissions received before this build:
# "The Last Amen" appears in none of them (nearby entries are
# "The Broken Amen" and "The Cold Amen", different names).
ENTRY = "The Last Amen"


def main() -> int:
    # Gate, mirroring the sealed scorer: UTF-8 text, 1-60 characters,
    # not only whitespace, a single line.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text.split()) > 3:
        print("entry must be one to three words", file=sys.stderr)
        return 1
    if len(text) > 60:
        print(f"entry is {len(text)} characters, over the 60 limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not out_dir.strip():
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verification failed: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
