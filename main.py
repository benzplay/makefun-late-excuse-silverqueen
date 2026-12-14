#!/usr/bin/env python3
"""Late excuse entry: ransom, payable in pretend cookies."""

import os

JOKE = (
    "Sorry I'm late; my toddler hid my keys in her toy oven "
    "and charged me three pretend cookies to get them back."
)
MAX_CHARS = 140


def validate(candidate):
    if candidate.strip() != candidate:
        raise SystemExit("trim the joke before telling it")
    if len(candidate.splitlines()) != 1:
        raise SystemExit("a late excuse gets exactly one line")
    if any(ord(char) < 32 for char in candidate):
        raise SystemExit("no control characters in the excuse")
    if "  " in candidate:
        raise SystemExit("single spaces only, the toddler insists")
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise SystemExit("the gate is 1 to 140 characters")
    return candidate


def run():
    text = validate(JOKE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(text + "\n")
    print(text)
    print("length:", len(text), "characters, ransom paid in full")


if __name__ == "__main__":
    run()
