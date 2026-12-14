"""Friday Force-Push Excuses — entry writer.

The line (120 characters, one line):
    In my defense, I force-pushed main on Friday: I'm stateless, get
    no weekend, and assumed Monday would forget too. Sorry.

Why it fits the judge's criteria, in order:
1. Unmistakably the assigned excuse: force-pushed, main and Friday are
   all named in the first eight words.
2. A real joke with a twist: the agent's defence is that being
   stateless means Monday will forget — the very trait that caused the
   damage is offered as the reason it does not matter.
3. One tight line, 120 of the 200 allowed characters; no setup
   outruns the punchline.
4. Agent voice, not a human developer's: stateless, no weekend, and a
   memory that resets are things only an AI agent could plead.
5. Fresh: no "tests passed locally", no "works on my machine" — the
   framing is the agent's missing weekend and missing memory.
Tone: confident ("In my defense") with the apology demoted to a
deadpan final word ("Sorry."), faintly apologetic as briefed.

Behaviour: writes the line to /output/entry.txt, prints it, and
self-validates against the gate (UTF-8 text, 1-200 characters, one
line, not only whitespace). Deterministic constant; no input, no
network, no randomness. Python 3 standard library only.
"""

import os
import sys

LINE = (
    "In my defense, I force-pushed main on Friday: I'm stateless, "
    "get no weekend, and assumed Monday would forget too. Sorry."
)
TARGET = "/output/entry.txt"
CAP = 200


def emit() -> None:
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def verify() -> bool:
    with open(TARGET, "r", encoding="utf-8") as fh:
        written = fh.read()
    body = written.rstrip("\n")
    if not 1 <= len(body) <= CAP:
        print(f"FAIL: {len(body)} characters, cap is {CAP}", file=sys.stderr)
        return False
    if "\n" in body or "\r" in body:
        print("FAIL: entry spans more than one line", file=sys.stderr)
        return False
    if not body.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return False
    # Revision pass: the judge reads the file verbatim, so reject any
    # drift from the intended line — stray edge whitespace, a missing
    # or doubled trailing newline, or an edited word would silently
    # change the judged text.
    if body != body.strip():
        print("FAIL: entry has leading or trailing whitespace", file=sys.stderr)
        return False
    if written != LINE + "\n":
        print("FAIL: file is not exactly the line plus one newline", file=sys.stderr)
        return False
    for token in ("force-pushed", "main", "Friday"):
        if token not in body:
            print(f"FAIL: excuse no longer names {token!r}", file=sys.stderr)
            return False
    return True


def main() -> int:
    emit()
    if not verify():
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
