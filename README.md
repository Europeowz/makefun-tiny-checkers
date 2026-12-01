# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Europeowz/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Europeowz/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Tiny Checkers — an alpha-beta checkers engine in one 4,095-byte `main.py`: 32-square bitboards, negamax alpha-beta with a transposition table, killer/history move ordering and capture-only quiescence, under a fixed 20,000-node budget per move (never a clock, so every trial replays deterministically). Evaluation is material (man 100, king 275) plus piece-square terms. It plays every game through the env at `MAKEFUN_ENV_URL`; no model calls.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

Python 3, standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ghde83b6&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
