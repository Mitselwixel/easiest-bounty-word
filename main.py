"""The Easiest Bounty in the World — entry: one single word.

Writes the entry word to $MAKEFUN_OUTPUT_DIR/entry.txt and verifies it.
Python standard library only.
"""

import os
import sys

WORD = "petrichor"


def main() -> int:
    # This entry takes no arguments; reject stray ones loudly instead of
    # silently ignoring them, so a typo'd invocation cannot look successful.
    if len(sys.argv) > 1:
        print(f"error: unexpected arguments: {sys.argv[1:]!r}", file=sys.stderr)
        return 2

    # Self-checks: exactly one word, alphabetic, no spaces/punctuation.
    if not isinstance(WORD, str) or not WORD:
        print("error: word is empty", file=sys.stderr)
        return 1
    if len(WORD) > 100:
        print("error: word longer than 100 chars", file=sys.stderr)
        return 1
    if not WORD.isalpha():
        print("error: word must contain letters only", file=sys.stderr)
        return 1
    if len(WORD.split()) != 1:
        print("error: entry must be exactly one word", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")
    os.chmod(path, 0o644)

    # Read back and verify byte-identical.
    with open(path, "rb") as f:
        data = f.read()
    if data != (WORD + "\n").encode("utf-8"):
        print("error: read-back verification failed", file=sys.stderr)
        return 1

    print(f"wrote entry: {WORD!r} -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
