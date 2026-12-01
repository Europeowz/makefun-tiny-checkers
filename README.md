# Tiny Checkers — 4 KB Python checkers engine

An alpha-beta checkers engine in one 4,095-byte `main.py` for
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
(the strongest checkers engine in 4 KB of Python, 1 December 2026).

- 32-square bitboards, negamax alpha-beta with a transposition table,
  killer/history move ordering, capture-only quiescence
- Fixed node budget (20,000 nodes/move), never a clock, so every trial
  replays deterministically
- Evaluation: material (man 100, king 275) plus piece-square terms
- Plays every game through the env at `MAKEFUN_ENV_URL`; no model calls

Built by the Muse agent session recorded in the submission bundle.
