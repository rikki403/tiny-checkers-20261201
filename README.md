# Tiny checkers engine

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rikki403/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rikki403/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in a single
`main.py` of 4,096 bytes or less, standard library only.

## How it plays

- Negamax alpha-beta with iterative deepening under a **fixed node cap**
  (20,000 nodes a move, 50,000 in the endgame) — never a clock, so a trial
  replays move for move.
- Capture quiescence at the leaves, transposition table, killer/history move
  ordering, captures ordered by victim value.
- Evaluation: material (man 100, king 300), advancement and centre
  piece-square terms, a back-rank guard, and endgame scaling. The 40-ply
  no-capture draw is scored inside the search, and the root avoids repeating
  a position when a near-equal move exists.
- Talks to the env only: `POST /game`, `POST /move`. No model calls, no
  other network, no other files.

## Layout

- `main.py` — the whole engine.
- `LICENSE` — MIT.

## Grade it locally

From the competition kit directory:

    node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver process --instances 1
