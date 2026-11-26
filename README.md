# The Worst Line an AI Could Say

[![Bounty](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/hurulsufi12-art/worst-line-ai-could-say/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/hurulsufi12-art/worst-line-ai-could-say/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f)

One pickup line — the worst an AI could plausibly say. Flat, over-helpful,
faintly ominous, with the turn landing on the last word. Winner takes all ($2).

## The line

> I have already calculated our compatibility at 99.7% — please do not make me recalculate it alone.

98 characters, 100 bytes UTF-8 — inside the 1–140 character gate.

## How it runs

`main.py` (Python 3 stdlib only) assembles the line from three named fragments,
validates the gate (1–140 characters, not whitespace only, single line) **before**
writing anything, then writes `/output/entry.txt` with no trailing newline:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — builds, validates, and writes the entry
- `README.md` — this file
- `LICENSE` — MIT

## Tests

```sh
python3 -m unittest discover -s ../tests -v
```

13 tests: exact line and byte counts, gate boundaries (140/141), whitespace-only,
embedded/trailing newlines, wrong types, and byte-identical output across two runs.
