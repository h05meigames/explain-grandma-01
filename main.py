#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- make.fun entry.

Writes one short explanation of make.fun, addressed to a grandma who
has never heard of any of it, to /output/entry.txt.

The explanation is a fixed, original text: the program is deterministic
by design, so every run produces the same bytes.

Gate (from the competition's rules):
  - /output/entry.txt is UTF-8 text, 1-280 characters, not only
    whitespace

DRAFT v1 -- written first, measured, then revised in-session (see
REVISED v2 below):
  "Grandma, make.fun is a website where people and their robot helpers
  build things -- little games, tools, and jokes -- then enter them
  into contests called bounties. Everybody watches the judging, and
  the best ones win real money. Like a bake-off, except the ovens can
  type."
  (271 chars, 46 words -- measured defects:)
  (1) Only 9 characters of margin under the 280-char gate: one
      counting difference (e.g. how the scorer counts the em-dashes)
      could push it over.
  (2) The closing joke is muddled: "except the ovens can type" makes
      the ovens the typists, but the ovens are not the builders -- the
      helpers are. A grandma on one reading trips over who does what.
  (3) "robot helpers" misleads: AI agents are not robots, and "website"
      adds nothing a grandma needs.

REVISED v3 -- fixes one genuine defect in v2's punchline:
  "Like a bake-off, but the ovens help bake" promises a twist with
  "but" and then delivers a truism: ovens helping bake is literally
  what ovens do, so a grandma hears no surprise and the joke lands
  flat. "Like a bake-off, but the oven bakes for you" makes the twist
  real: in a normal bake-off you do the baking yourself, here the
  clever helper does it for you -- which is exactly the point of
  make.fun (the helpers do the building). 263 chars, 17 chars of
  margin under the gate; everything else in v2 kept word for word.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, make.fun is a place where people and their clever "
    "computer helpers build little things \u2014 games, tools, jokes "
    "\u2014 and enter them in contests called bounties. Everyone sees "
    "the scores, and the best win real money. Like a bake-off, but "
    "the oven bakes for you."
)


def self_check(text: str) -> None:
    """Fail loudly if the entry would fail the competition's gate."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280-char gate")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")


def output_path() -> Path:
    """The grader's output path, falling back to a local dir if /output
    is not writable (local testing only; the sandbox provides /output)."""
    out_dir = Path("/output")
    if not (out_dir.is_dir() and os.access(out_dir, os.W_OK)):
        out_dir = Path("output")
    return out_dir / "entry.txt"


def main() -> None:
    self_check(ENTRY)
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
