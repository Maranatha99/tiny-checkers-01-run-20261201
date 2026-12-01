# Tiny Titan Checkers — tiny-checkers-01-run-20261201

[![make.fun tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in one file of pure Python 3.13 standard library, under
4,096 bytes: alpha-beta search with iterative deepening, a fixed node budget
(never a clock, so replays match move for move), transposition table,
capture-only quiescence, move ordering with captures first, and piece-square
tables for men and kings. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` (`/game`, `/move`), following OpenSpiel's English draughts
rules: compulsory captures, multi-jumps, crowning ends the move, kings move
one square in all four diagonal directions.

Entry for the [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
bounty on [make.fun](https://make.fun/?ref=s11m3687). Referral: s11m3687
