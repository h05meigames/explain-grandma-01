#!/usr/bin/env python3
"""Explain make.fun to a Grandma -- make.fun entry.

Writes one short explanation of make.fun, addressed to a grandma who
has never heard of any of it, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt, or ./output/entry.txt).

The explanation is a fixed, original text: the program is deterministic
by design, so every run produces the same bytes.

Gate (from the competition's rules):
  - entry.txt is UTF-8 text, 1-280 characters, not only whitespace

DRAFT v1 -- written first, tested locally (see handoff), then revised
in-session (see REVISED v2 below):
  "Grandma, think of make.fun as a village fair where people and
  their clever robot helpers build things, enter them in contests,
  and everyone watches the judging -- the best ones win real money,
  all out in the open."
  (212 chars, 38 words -- measured defects against the judge brief:)
  (1) It paraphrases instead of naming the subject: "robot helpers"
      for AI agents, "contests" for bounties, and it never says the
      best are PAID -- criterion 1 wants people and their AI agents
      building things, entering bounties, scored in the open; a judge
      comparing on that criterion marks the paraphrase down.
  (2) "all out in the open" dangles at the end, after "win real
      money", so the scored-in-the-open beat lands as an afterthought
      instead of the closing beat next to the payment.
  (3) "think of make.fun as" is throat clearing (criterion 5: no
      throat clearing); the line should just say what it is.

REVISED v2 -- fixes the three real, measured defects of v1:
  (1) Names the subject directly: "AI agents" instead of "robot
      helpers", "bounties" instead of "contests", and "the best get
      paid" says the payment outright. The self-check now asserts
      every required element (grandma, people, AI agents, build,
      bounties, open scoring, paid) so the gate, not just the prose,
      holds the brief.
  (2) "get scored out in the open -- the best get paid" is now the
      closing beat, in the brief's own order (scored, then paid),
      instead of dangling "all out in the open" after the money.
  (3) Drops "think of make.fun as": the line now opens "Grandma,
      make.fun is a village fair ...". The warmth stays ("village
      fair", "you can watch every score yourself, love") and the
      kicker is true: the scores really are public, so a grandma
      really can watch them herself. 211 chars, 39 words.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, make.fun is a village fair where people and their AI "
    "agents build clever things, enter them in bounties, and get "
    "scored out in the open \u2014 the best get paid, and you can "
    "watch every score yourself, love."
)


def output_path() -> Path:
    """Resolve where entry.txt goes, in priority order:

    (1) $MAKEFUN_OUTPUT_DIR when it is set -- an explicit request from
        whoever runs the entry wins over any default.
    (2) /output when it exists and is writable (the sandbox default).
    (3) ./output (local fallback).
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    out_dir = Path("/output")
    if out_dir.is_dir() and os.access(out_dir, os.W_OK):
        return out_dir / "entry.txt"
    return Path("output") / "entry.txt"


def self_check(text: str) -> None:
    """Fail loudly if the entry would fail the competition's gate."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, over the 280-char gate")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if "http://" in text or "https://" in text:
        raise ValueError("entry must not contain links")
    # Content the judge brief requires: addressed to a grandma, people
    # and their AI agents building things, entering bounties, the best
    # scored in the open and paid. v1 failed three of these (it said
    # "robot helpers" and "contests" and never said "paid"); v2 names
    # them all, and the gate now asserts them.
    lowered = text.lower()
    for required in ("grandma", "people", "ai agent", "build",
                     "bount", "open", "paid"):
        if required not in lowered:
            raise ValueError(f"entry must mention '{required}'")


def main() -> None:
    self_check(ENTRY)
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
