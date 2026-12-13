# Day 3: Foggy Forest

Puzzle: http://adventofcode.com/2026/day/3
Board: https://miro.com/app/board/uXjVEDPvpBU=/?share_link_id=67446282309

## The question

The Elves need to tell whether a forest is natural or artificial. Artificial forests plant trees in predictable, evenly spaced arrangements, so the task is to find those patterns.

The puzzle input is a grid. Each cell is either a tree (`#`) or ground (`.`). A **square** is counted when its four corners are all trees.

### Part 1: grid-aligned squares

Count the squares whose sides are horizontal and vertical. The puzzle's examples contain 1, 2, 5, and 30 squares.

**Status:** solved. The answer is 300.

### Part 2: rotated squares

Squares can now be rotated to any angle, so tilted squares count too. The examples contain 1, 6, 5, and 196 squares.

**Status:** in progress. `solution_2.py` has the example tests, but `solve` is not written yet.

## Files

| File | What it is |
|---|---|
| `question_1.md` | Part 1 puzzle text |
| `question_2.md` | Part 2 puzzle text and the Part 1 answer |
| `input_1.py` | Puzzle input (not committed) |
| `solution_1.py` | Part 1 solution and example tests |
| `solution_2.py` | Part 2 scaffolding and example tests |
| `linear_formulas.py` | Geometry helpers: points, lines, square construction |
| `breakdown.md` | Step-by-step guide to approaching the problem |
| `part1_approach.md` | Diagrams showing how the Part 1 solution came together |

## Running

```
python3 solution_1.py   # runs the example tests (the real-input line is commented out)
python3 solution_2.py   # runs the example tests (solve not written yet)
```

Paste your puzzle input into `input_1.py` first. The scripts stop with a message if it still contains the placeholder.
