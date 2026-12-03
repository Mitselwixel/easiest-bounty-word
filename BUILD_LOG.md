# Build Log — The Easiest Bounty in the World

## Entry

**petrichor** — the smell of earth after rain.

## What was built (3 Dec 2026, ~21:36 WIB)

All files written fresh in `~/workspace/make-fun/entries/easiest-bounty-word/`:

- `main.py` — stdlib only. Holds the word as a constant, self-checks
  (exactly one word, alphabetic, no spaces/punctuation, 1–100 chars),
  writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
  chmods the FILE 0644 (never `/output` itself), reads back and verifies
  byte-identical.
- `README.md` — title, bounty link, the entry word, rationale
  (petrichor chosen over sonder/limerence/apricity on beauty, evocativeness
  and shared sensory recognition), how to run.
- `BUILD_LOG.md` — this file.
- `LICENSE` — MIT, copied from the fridge-raid-breakfast entry.
- `owner.json` — wallet `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.

## Local test

```
MAKEFUN_OUTPUT_DIR=/tmp/easiest-test python3 main.py
```

- Exit code: 0
- Output: `wrote entry: 'petrichor' -> /tmp/easiest-test/entry.txt`
- File content: `petrichor\n` (verified with od — exactly the word + newline)
- File mode: 644
- Word count: 1

## Status

Ready for bundle + submit (top-level step, not done here).
