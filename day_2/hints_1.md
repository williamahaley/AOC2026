# Day 2 Part 1 — Hints

Your loop calls `waypath.index(point)`, which starts searching from the beginning of the string every time. That's why it never moves forward.

## 1. `str.index` takes a start position

```python
"roygbvroygbv".index("o", 2)   # -> 7  (searches from position 2 onward)
```

Keep a `pos` variable for where the robot is now, and search from `pos + 1`. You add 1 because the robot never stays where it is: a matching colour right under it doesn't count. That's why `r` from a red waypoint is a distance of 6. The distance travelled on each step is just `new_pos - pos`.

## 2. The string will run out

Your `waypath` is only 48 characters, and the real program is long, so `index` will eventually raise a `ValueError`. You could make the string longer, but it's cleaner to drop it. Since the pattern repeats every 6 waypoints, you only need to know:

- the robot's colour position, from 0 to 5 (`"roygbv".index(colour)` gives you this)
- how far forward the target colour is from there

Try `%` (modulo) on the difference between those two positions, and watch the case where the result comes out as 0.

## 3. Two small things in `main`

- `waypoints = "obbvb"` is hard-coded, so you're always running the first example rather than `input`.
- You already have a `tests` dict. Loop over it and `assert main(prog) == expected` so you can check each idea quickly. That means `main` needs to `return` the total.
