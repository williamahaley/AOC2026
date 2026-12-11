# Day 2, Part 2: Walking through the first example

The example program is `rybryb`. The Elves can only rearrange its letters, and the goal is to pick an order that makes the robot travel as far as possible. The answer for this example is a total distance of **32**, reached with the rearranged program `rrbbyy`.

## The setup

- The waypoints repeat `r o y g b v` (red, orange, yellow, green, blue, violet), so the colours sit at positions 0 to 5 in each cycle.
- The distance to the next waypoint of a colour is how far forward, around the cycle, that colour's position is from the robot's current colour. If the colour is the same as the robot's, the distance is 6, because it has to go all the way round.
- From red, the options are: `r` = 6, `y` = 2, `b` = 4.

## The rule

At each step, use the remaining instruction that gives the biggest distance from the robot's current colour.

## Step by step

| Step | Robot is on | Letters left | Best choice | Distance | Running total |
|---|---|---|---|---|---|
| 1 | red | r, b, b, y, y, r | `r` (6) | 6 | 6 |
| 2 | red | b, b, y, y, r | `r` (6) | 6 | 12 |
| 3 | red | b, b, y, y | `b` (4) beats `y` (2) | 4 | 16 |
| 4 | blue | b, y, y | `b` (6) | 6 | 22 |
| 5 | blue | y, y | `y` (4) | 4 | 26 |
| 6 | yellow | y | `y` (6) | 6 | 32 |

The rearranged program is `r r b b y y`, and the total is 6 + 6 + 4 + 6 + 4 + 6 = **32**.

Note that step 2 looks the same as step 1 because the robot is still on red. Step 4 is the first time the robot is on a colour other than red, and that's where the choices change: `b` now gives 6, not 4.

## Diagram

```mermaid
flowchart LR
    S(["Start: red waypoint<br/>total = 0"]) --> A["1. r  (+6)<br/>now on red<br/>total = 6"]
    A --> B["2. r  (+6)<br/>now on red<br/>total = 12"]
    B --> C["3. b  (+4)<br/>now on blue<br/>total = 16"]
    C --> D["4. b  (+6)<br/>now on blue<br/>total = 22"]
    D --> E["5. y  (+4)<br/>now on yellow<br/>total = 26"]
    E --> F["6. y  (+6)<br/>now on yellow<br/>total = 32"]
    F --> G(["Done: 32"])
```

## Why `rybryb` gives 32 and not something else

The rule picks the largest distance available at each step, so the order is fixed once the first choice is made. From red, the first `r` gives 6, and the same goes for the second `r`. Once both `r`s are used, the robot has to choose between `b` (4) and `y` (2), so it picks `b`. After that, every choice is forced to be the biggest one left, and the total comes out to 32.
