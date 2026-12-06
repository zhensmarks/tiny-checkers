# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zhensmarks/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zhensmarks/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB English draughts engine for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) "strongest checkers engine in 4 KB of Python" bounty.

## Run it

```bash
MAKEFUN_ENV_URL=<env url> python3.13 main.py
```

## How it works

- One 64-bit board: men and kings for each colour, diagonal shift masks for capture detection.
- Legal move generation in the OpenSpiel dialect: compulsory capture, free choice of jump, jumps chained while they can go on, a man crowned on reaching the far rank ends its move.
- Search: iterative deepening with a transposition table, move ordering by capture count and the previous best move, principal-variation search at the root, and a fixed node budget rather than a clock, so every replay plays the same moves.
- Evaluation: material (man 100, king 145), rank-piece tables, back-rank and centre bonuses.
- Talking to the env: `MAKEFUN_ENV_URL`, `POST /game`, `POST /move`.

`main.py` is the whole engine; it reads no other file and makes no model call.

## Style

Golfed for the size cap: short names, dense bit arithmetic, no comments. The behaviour is covered by a perft check (7, 49, 302, 1469 for depths 1-4) and by replaying recorded trials.

MIT licensed.
