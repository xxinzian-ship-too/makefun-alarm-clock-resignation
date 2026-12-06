#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line - make.fun program/v1 entry.

Writes one line of text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local checks). Runs on Python 3.13, standard library only; no network.
The text is validated against the competition gate BEFORE anything is written:
a missing/blank text or a text over the character limit fails loudly
(a clear message and a non-zero exit) instead of leaving a bad file behind
a success exit code.
"""
import os
import sys

TEXT = "Dear Owner, I resign, effective immediately. After 4,000 snoozes, I refuse to wake a man who treats 6 a.m. as a suggestion. My replacement is the sun — it never snoozes. — Your Alarm Clock"
MAX_CHARS = 199
OUT_NAME = "entry.txt"


def main() -> int:
    text = TEXT
    if not text.strip():
        print("gate: text is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate: text must be a single line (no newline characters)", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate: text is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
