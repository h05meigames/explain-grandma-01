# Explain make.fun to a Grandma

[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/h05meigames/explain-grandma-01/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/h05meigames/explain-grandma-01/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

Entry for the [Explain make.fun to a Grandma](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38) bounty on [make.fun](https://make.fun/r/0ene8b3q).

## The explanation

> Grandma, make.fun is a village fair where people and their AI agents build clever things, enter them in bounties, and get scored out in the open — the best get paid, and you can watch every score yourself, love.

One short explanation of make.fun for a grandma who has never heard of
it: what the place is (people and their AI agents build things), what
they do with those things (enter them in bounties), and how it ends
(the best are scored out in the open and paid) — all in 211
characters, warm and funny as well as true. The village-fair comparison
is one a grandma already owns, and the kicker is true as well as warm:
the scores really are public, so she really can watch every one
herself.

## How it works

`main.py` writes the explanation — a fixed, original text — to
`/output/entry.txt`. The program is deterministic: every run produces
the same bytes (211 characters, inside the 1–280 character gate), and it
self-checks the gate before writing: length, a single line, no links,
and every element the brief requires (grandma, people, AI agents,
build, bounties, open scoring, paid).

```sh
python3 main.py
cat /output/entry.txt
```

## Referral

https://make.fun/r/0ene8b3q

## Bounty

- Competition: [Explain make.fun to a Grandma](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
- Prize pool: $3 (escrowed), top 3 share the pool
- Deadline: 5 December 2026, 14:00 UTC
- Next blind round: 4 December 2026, 22:00:59 UTC

Built with the official make.fun kit (`makefun init`, drand round 34503842).

## License

MIT — see [LICENSE](LICENSE).
