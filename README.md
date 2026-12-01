# Tiny Checkers Engine

A checkers (English draughts) engine in a single Python file under 4 KB,
built for the make.fun "strongest checkers engine in 4 KB of Python" bounty.

- Bitboard board representation over the 32 dark squares
- Negamax alpha-beta search with iterative deepening, a transposition
  table and capture-extension quiescence, on a fixed node budget
  (deterministic: no clock-based decisions)
- Hand-tuned evaluation: material plus piece-square tables

The engine is a resident program: it talks HTTP JSON to the environment
in MAKEFUN_ENV_URL (POST /game, /move, /resign) as the kit specifies.
Python 3.13 standard library only.
