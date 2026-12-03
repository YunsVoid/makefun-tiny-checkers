[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/YunsVoid/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/YunsVoid/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in 4,096 bytes of Python for make.fun
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201):
the strongest checkers engine in 4 KB of Python.

`main.py` (4,046 bytes) is the whole engine. It talks to the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays up to 24 games
against the house ladder. No model calls, no other network, no clock in
the search: every move comes from a fixed node budget, so a replay plays
the same games move for move.

## How it plays

- 32-square board, precomputed step/jump tables; compulsory captures
  with full multi-jumps, crowning ends the move.
- Negamax alpha-beta with a transposition table (kept across the whole
  trial), killer moves, TT-move-first ordering, and quiescence through
  forced captures at the leaves.
- Iterative deepening to a fixed budget of 25,000 nodes a move
  (about 0.2 s a move here); a lone legal move is played at once.
- Evaluation: material (man 100, king 275) plus piece-square terms for
  men (advance, back-rank guard, centre) and kings (centralisation),
  and a mobility term (+5 per piece with a free step).

## Files

- `main.py` — the engine (Python 3.13, standard library only)
- `LICENSE` — MIT
