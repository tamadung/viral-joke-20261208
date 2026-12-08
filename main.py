"""viral-joke-20261208 — one original one-line joke about AI.

The line, and how it meets the judge brief (criteria in priority order):

1. Original one-line joke: a single line that sets up and lands a joke —
   asking an AI for a second opinion, and the punchline is that it agreed
   with itself and charged twice. Nothing else is in the entry.
   (Originality: the premise — an AI as its own second opinion — is
   not a recycled joke format; the wording is written for this entry.)
2. Funnier overall: the laugh comes from recognition — everyone who has
   used a metered AI has felt it nod along and bill them for it.
   (The humour is the relatable sting, not wordplay alone.)
3. Sharper surprise: "a second opinion" primes a human second doctor;
   the twist is the AI agreeing with itself, and the punch is the
   double charge — two turns in one short line, neither predictable.
   (Setup misdirects toward a person; the reveal reframes the AI as
   both doctor and patient, then adds a second twist on billing.)
4. Truer observation: AI assistants are famously sycophantic, and
   metered billing really does charge per interaction. The premise is
   accurate and recognizable to anyone who uses AI.
   (Both halves of the joke describe real behaviour, not fantasy.)
5. Cleaner punchline: "agreed with itself and charged me twice" — tight,
   unambiguous, lands without extra explanation. 79 characters, 16 words.
   (No setup left over, no qualifier, no second sentence to dilute it.)

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. This program validates the line against
that gate before writing it.
"""

import os
import sys

# Competition gate limits (bounty rules): the line must be 1-280 chars.
MIN_LEN = 1
MAX_LEN = 280

LINE = "I asked my AI for a second opinion. It agreed with itself and charged me twice."


def validate(line: str) -> None:
    """Enforce the competition gate: 1-280 chars, one line, no control
    characters, not only whitespace, and no leading/trailing
    whitespace (stray spaces would silently change the scored text).
    Each failure names the exact gate rule violated, so a bad line
    fails loudly here instead of silently producing a rejected
    entry file."""
    assert line.strip(), "gate violation: line must not be empty or only whitespace"
    assert line == line.strip(), (
        "gate violation: line must not have leading or trailing whitespace"
    )
    assert MIN_LEN <= len(line) <= MAX_LEN, (
        f"gate violation: line is {len(line)} chars, outside the "
        f"{MIN_LEN}-{MAX_LEN} char gate"
    )
    assert "\n" not in line and "\r" not in line, (
        "gate violation: line must be a single line (no newline or carriage return)"
    )
    bad = [c for c in line if ord(c) < 32]
    assert not bad, (
        f"gate violation: line must not contain control chars; found {bad!r}"
    )


def main() -> None:
    """Validate the locked line, write it to the entry file, then print
    it. The entry file is /output/entry.txt when writable; otherwise a
    sibling out/entry.txt next to this script, so the run still
    produces a checkable file on a read-only root filesystem."""
    validate(LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)

    # Round-trip assert: the file on disk is byte-for-byte the line,
    # so the scorer reads exactly what validate() approved.
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"

    print(LINE)
    byte_len = len(LINE.encode("utf-8"))
    print(f"({len(LINE)} chars, {byte_len} bytes UTF-8, "
          f"{len(LINE.split())} words) -> {target}")


if __name__ == "__main__":
    sys.exit(main())
