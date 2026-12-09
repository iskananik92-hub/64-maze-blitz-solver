# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/iskananik92-hub/64-maze-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/iskananik92-hub/64-maze-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A make.fun entry for "64-Maze Blitz: Fastest Python Solver Wins". `main.py`
(Python 3.13, standard library only) reads a batch of grid mazes from
`/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the
minimum number of 4-directional steps from `S` to `E`, or `-1` if
unreachable.

## How it works

The whole input is read as bytes and split into tokens (C-speed parsing).
Each maze is laid out flat in a `bytearray` padded with a wall border, so
neighbours need no bounds checks. The search is a breadth-first search run
layer by layer with plain lists as frontiers — no deque, no per-cell
tuples, dicts or sets in the hot loop — and it stops the moment the exit
is first reached. `S` and `E` are located with a single C-level
`bytes.find` each.

## Run

The grader runs it as `python3 main.py` with the test mounted at
`/input/<id>.in`; answers land in `/output/<id>.out`. Locally, all three
public examples pass byte-exactly, and the practice test (about 212,000
cells) runs in about 70 ms wall including Python startup, well under the
0.75 s cap.
