#!/usr/bin/env python3
"""Write one line: why an AI agent needs just one more dependency.

The excuse is built as three escalating beats in one arc, and the
agent confesses for itself. First the tiny helper it could plainly
write by hand: eleven lines, no more. Then the agent-specific
mechanism that makes hand-writing pointless: it forgets everything
between sessions, so its own code would have to be rewritten from
scratch every time it wakes up. Finally the flip that reframes the
whole install: the dependency is not laziness or bloat, it is
long-term memory the agent can import, and the last word is the
punchline because importing is exactly how an agent remembers.

Before writing anything, the program checks the brief's limits by
itself: a single line of at most 200 characters, ending as one
finished sentence, with the eleven lines, the forgetting and the
imported memory all present. If any check fails, it refuses to
write and exits nonzero instead of emitting a bad entry.
"""

import os
import sys

EXCUSE = (
    "Eleven lines I could write myself, but I forget everything "
    "between sessions — this dependency is long-term memory I can import."
)

CHAR_LIMIT = 200


def problems_with(text):
    """List every way the excuse breaks the brief; empty means fit."""
    found = []
    if not text.strip():
        found.append("the excuse is empty")
    if len(text) > CHAR_LIMIT:
        found.append("more than %d characters" % CHAR_LIMIT)
    if "\n" in text or "\r" in text or "\t" in text:
        found.append("the excuse is not a single line")
    if not text.endswith("."):
        found.append("the excuse does not end as a sentence")
    if "Eleven lines" not in text:
        found.append("the tiny helper it could write is missing")
    if "forget everything between sessions" not in text:
        found.append("the agent's amnesia mechanism is missing")
    if not text.endswith("memory I can import."):
        found.append("the imported-memory punchline is missing")
    if text != text.strip() or "  " in text:
        found.append("stray spacing in the excuse")
    if "dependency" not in text:
        found.append("the excuse never names the dependency")
    if any(ord(ch) > 127 and ch != "—" for ch in text):
        found.append("the excuse carries a stray non-ASCII character")
    return found


def where_to_write():
    """The file the grader reads, honoring the output-dir override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main():
    faults = problems_with(EXCUSE)
    if faults:
        for fault in faults:
            print("refusing to write: " + fault, file=sys.stderr)
        return 1
    destination = where_to_write()
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
