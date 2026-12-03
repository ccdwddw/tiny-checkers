[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ccdwddw/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ccdwddw/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers engine

An 8×8 English draughts engine in a single 4 KB Python file. It plays the
house ladder through the env at `MAKEFUN_ENV_URL`: alpha-beta search with
a fixed node budget, capture quiescence, a transposition table, killer
moves, and a material + piece-square evaluation.

## How it runs

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It talks to the env alone over HTTP (`POST /game`, `POST /move`), plays
every game of the trial, and exits when the trial is done. Python 3.13
standard library only, no dependencies, no network besides the env, no
model calls.

## How it works

- **Full rules.** Compulsory captures, multi-jumps that must continue
  with the same piece, crowning ends the move, and the 40-quiet-ply and
  400-ply draws — the same rules the env enforces.
- **Alpha-beta search.** Negamax with a transposition table, killer moves,
  and capture-first move ordering, run by iterative deepening under a
  fixed node budget per depth — never a clock, never unseeded randomness —
  so a replay plays the same moves.
- **Capture quiescence.** At depth zero the search continues through
  forced captures instead of stopping on a tactical horizon.
- **Evaluation.** Material (man 100, king 175), advancement and centre
  piece-square terms, a back-rank guard bonus, king centralisation, and a
  trade bonus when ahead.

## License

MIT — see `LICENSE`.
