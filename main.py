#!/usr/bin/env python3
"""Entry for make.fun bounty u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09 (v2).

Writes the v2 excuse line to /output/entry.txt as UTF-8 with no
trailing newline, then reads it back and verifies the exact bytes. The gate for this bounty is 1-120 characters, not only
whitespace. Standard library only; no network, no stdin.
"""

import os
import sys

LINE = (
    "My elevator died at 8:47 with me, 2 couriers, and a dog inside "
    "\u2014 at 9:00 my boss met my empty chair. It took notes."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )


def main():
    check_gate(LINE)
    data = LINE.encode("utf-8")

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)

    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("read-back bytes differ from intended entry")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise ValueError("entry file must not end with a newline")
    decoded = written.decode("utf-8")
    check_gate(decoded)
    if decoded != LINE or len(written) != len(data):
        raise ValueError("read-back text differs from intended entry")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
