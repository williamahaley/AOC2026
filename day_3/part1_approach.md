# Day 3 Part 1: how the solution came together

## The big picture

The solution turns the map into tree coordinates, then asks each tree whether it is the top-left corner of a square.

```mermaid
flowchart TD
    A["Puzzle input: text grid of # and ."] --> B["Split into rows and characters"]
    B --> C["Dict: Point(row, col) to character"]
    C --> D["Keep only the # positions as trees list"]
    D --> E{"For each tree"}
    E --> F["can_square: find other trees on the same row"]
    F --> G{"Partner to the right of this tree?"}
    G -- no --> E
    G -- yes --> H["SquareFromTopLine builds the square below the edge"]
    H --> I{"All four corners are trees?"}
    I -- no --> E
    I -- yes --> J["Add 1 to the count"]
    J --> E
    E -- all trees done --> K["Return total square count"]
```

## How each piece was reached

```mermaid
flowchart TD
    S["Start: read the puzzle"] --> Q1["Idea: squares are defined by a top edge and a size"]
    Q1 --> Q2["Need positions, not characters"]
    Q2 --> Q3["Build Point objects from the grid"]
    Q3 --> Q4["Reuse Line and SquareFromTopLine from linear_formulas"]
    Q4 --> Q5["Run tests: got 2x the expected counts"]
    Q5 --> Q6["Find cause: partners to the left also build squares, so each square is counted twice"]
    Q6 --> Q7["Fix: only partners with a larger column count"]
    Q7 --> Q8["Tests pass"]
    Q8 --> Q9["Performance: list lookups are O(n), switch to a set"]
    Q9 --> Q10["Part 1 answer confirmed: 300"]
```

## Why each step exists

| Step | Why |
|---|---|
| Grid to `Point` dict | Positions are what matter for the corner checks. |
| Trees list | Only `#` positions can be corners, so skip the `.` cells. |
| Same-row partners | A top edge needs two trees on the same row. |
| Right-side filter | Stops each square from being found twice (from its top-left and bottom-right corners). |
| `SquareFromTopLine` | Gives the other two corners for a horizontal top edge. |
| Corner check | A square counts only when all four corners are trees. |
| Set for lookups | Makes each corner check O(1) on average instead of O(n). |
