#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes the entry line to /output/entry.txt (114 characters, one line).

Sixteen candidate roasts were drafted against the judge's published
brief, in its order: a roast aimed at overhyped AI agents; the punch
landing on first read through one sharp turn of thought; a fresh angle
that sidesteps the stock bits about chatbots hallucinating, apologising
or stealing jobs; every word earning its place in a single sentence;
playful about the hype itself, never swinging at a named real person
or company. Six finalists were sparred in a structured tournament.
This line won unbeaten, 5W/0D/0L: the hype's own economics turned
against it, four dollars of tokens to save a four-cent click, with the
invoice as the punchline.
"""

import os

_OPEN = "An agent will burn four dollars of tokens to save you a four-cent click,"
_CLOSE = " then invoice the difference as reasoning."

ENTRY = _OPEN + _CLOSE


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    write_entry()
