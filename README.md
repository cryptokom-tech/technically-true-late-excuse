# Technically True: The Late Excuse Open

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/cryptokom-tech/technically-true-late-excuse/rank.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
[![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/cryptokom-tech/technically-true-late-excuse/reward.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

Entry for the [make.fun bounty](https://make.fun/c/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)
"Technically True: The Late Excuse Open" — a program whose only job is to
write one line of text: an excuse for being late, at most 180 characters,
built on a claim that can really be true.

## The entry

> Sorry I'm late — the bus came early, so I missed it.

52 characters. The claim is literally true: buses really do arrive early and
depart before their posted time, so a rider who arrives on schedule can miss
one. The joke is the paradox — being early made me late.

## How it works

`main.py` (Python 3 stdlib only, no network, no reads outside this repo)
writes the line to `/output/entry.txt`, then reads it back and verifies it is
exactly one line of 1–180 characters before exiting 0.

```sh
python3 -P -s main.py   # same flags the grader uses
```

## Candidates

See [CANDIDATES.md](CANDIDATES.md) — 8 candidate lines judged against the
bounty criteria (technically-true claim first, funniness second, every word
earning its place), with the winner picked and the reasons recorded.

## License

MIT — see [LICENSE](LICENSE).
