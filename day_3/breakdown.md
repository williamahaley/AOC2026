# Day 3: How to break the problem down

This is a guide to thinking through the problem, not a solution. Work through each step yourself.

## 1. Restate the problem in one sentence

Part 1: count squares whose four corners are all trees, where the square's sides are aligned with the grid.

Part 2: count squares whose four corners are all trees, at any rotation.

If you can't say the goal in one sentence, stop and re-read `question_1.md` / `question_2.md` before going further.

## 2. Pick a representation

The map is text, but the logic is about *positions*. Turn the input into something you can ask questions of:

- Each tree is a coordinate, for example `(row, col)`.
- Store the trees in a **set**, so "is there a tree at this position?" is a fast lookup.
- Keep a **list** of trees when you need to loop over every tree.

Use the set for membership checks and the list (or the set) for iteration.

## 3. Think about what defines one square

A square is determined by just two things:

- Its **first edge**: two tree positions `a` and `b`.
- A **rotation direction**: which side of that edge the square sits on.

Once you know `a`, `b`, and the side, the other two corners are fixed. You don't need to search for them.

So the question becomes: for each pair of trees, what are the two missing corners, and are both trees?

## 4. Work out the missing corners

Treat the edge as a vector, `v = b - a`, with components `(dr, dc)`.

- Rotate `v` by 90 degrees in one fixed direction. A rotation by 90 degrees turns `(dr, dc)` into either `(-dc, dr)` or `(dc, -dr)`. Pick one and keep it.
- Starting from `b`, add the rotated vector to get corner `c`.
- Starting from `a`, add the same rotated vector to get corner `d`.

Check the result with a small example before you trust it. Draw a 2×2 square on paper, label the corners, and confirm that `a`, `b`, `c`, `d` go around the square in order.

## 5. Handle the double counting problem

This is the trap Part 1 fell into. Every square can be found from more than one starting pair, so you have to decide which pairs count.

For Part 2, the rule is:

- Each square has four edges.
- If you always build the square on the same side of an edge (the side your fixed rotation points to), then each square is produced by exactly one traversal direction around it.
- That gives **four** directed edges per square that each produce it.

So: count every valid (pair, rotation) result, then divide by 4.

Test this on the single-square example first. You should get 4 hits and a total of 1 after dividing.

## 6. Check the degenerate cases

- A tree paired with itself (`a == b`) has no edge. Skip it.
- Pairs whose rotated vector lands on the same point are not squares.
- Corners must be inside the map. The set lookup handles this automatically, because off-map positions simply aren't trees. Make sure your code doesn't crash on out-of-range indexes if you ever look at the grid directly.

## 7. Check your work against the examples

Build the examples up in order, because each one tests a different idea:

1. The four single-square maps (1 each): simple axis-aligned and tilted cases.
2. The two 6-square maps: several squares of different sizes sharing trees.
3. The 5-square map: overlapping squares.
4. The 7×7 all-tree grid (196): the stress test. If this is off, your counting or division by 4 is wrong.

Run `python3 solution_2.py` after each change. If a test fails, print the squares you found and compare them with the puzzle's diagram.

## 8. Think about speed

- Pairs of trees grow as the square of the tree count, so keep each check cheap.
- Membership checks should be O(1): use a set.
- Don't rebuild the set inside the loop.

## Quick checklist

- [ ] Input parsed into tree coordinates
- [ ] Trees stored in a set for lookups
- [ ] Each tree pair produces a candidate square, using a single rotation direction
- [ ] Self-pairs skipped
- [ ] Hits divided by 4
- [ ] All 8 examples pass in `solution_2.py`
- [ ] Real input run after the examples pass
