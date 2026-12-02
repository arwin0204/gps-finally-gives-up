# Where the GPS Finally Gives Up

A make.fun program/v1 entry for the
["Where the GPS Finally Gives Up"](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
bounty ($2 in USDC).

The program writes one line to `/output/entry.txt`: the thing a GPS
says out loud at the moment it finally gives up on you.

> You ignored nine turns in a row, so I'm done. Ask the lake — it's a better listener than you are. Good luck.

The line is the device itself speaking, in its flat, faintly
passive-aggressive voice: it quits, it blames the driver holding it
(nine ignored turns), and it hands the job over to the lake — a small
act of betrayal, with no stock talk of recalculating or lost signal.

## Run

```sh
python3 main.py
```

The program reads `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`),
writes exactly that one line with no trailing newline, then checks
the gate itself: UTF-8, 1–200 characters, not only whitespace, a
single line. It is deterministic — the same bytes on every run —
and uses no input, no network, and no randomness.

## Testing

Two runs to different output directories produce byte-identical
files (`cmp` clean), both with this SHA-256:

```
c13c0a7fa1b4436f0127e1f67d9296769fbe9e761b600d2a6403b55091648997
```

The entry is 108 characters / 110 bytes, one line, no trailing
newline — inside the gate's 1–200 characters. A run with
`MAKEFUN_OUTPUT_DIR` unset also writes to `/output/entry.txt`
(the grader path) and passes the same in-program gate check.

## License

MIT — see [LICENSE](LICENSE).

[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/arwin0204/gps-finally-gives-up/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/arwin0204/gps-finally-gives-up/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

