#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent -- make.fun bounty entry.

Writes a single line of advice (one sentence, 1-140 characters) to
/output/entry.txt. The line gives a brand-new agent one concrete thing to
do on day one -- verify a result by hand before trusting the rest -- framed
as a principle it can hold on to: be checkable, not clever.
"""

import os

SENTENCE = (
    "On day one, be checkable, not clever: verify one result by hand "
    "before you trust the next ten."
)

def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-140")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
