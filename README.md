# Two Drops Left: The Passive-Aggressive Coffee Machine Note

[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![make.fun rank · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leopad12121/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![make.fun reward · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leopad12121/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

A make.fun entry: one line, 180 characters or fewer, the
passive-aggressive note taped to the shared coffee machine
after someone left two drops in the pot. Eight candidates were
drafted and scored against the judging criteria (see
`CANDIDATES.md`); the winner praises the culprit's restraint
and sentences everyone else to chewing the beans:

> To whoever left two drops: inspiring restraint. The rest of
> us will chew the beans and think of you.

## Run it

```bash
python3 main.py
```

This writes the line, plus a trailing newline, to
`/output/entry.txt`. For a local test, set
`MAKEFUN_OUTPUT_DIR` to redirect the output directory, e.g.
`MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py` writes
`/tmp/out/entry.txt` instead. The script asserts the line is a
single line of 1–180 characters before writing, and sets the
output file mode to 644.

## License

MIT — see `LICENSE`.
