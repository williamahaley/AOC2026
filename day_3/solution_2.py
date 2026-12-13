import input_1

# Example maps from the part 2 question (rotated squares allowed), with their expected square counts.
tests = {
    """#...#
.....
.....
.....
#...#""": 1,
    """.#...
....#
.....
#....
...#.""": 1,
    """..#..
.....
#...#
.....
..#..""": 1,
    """....#..
.......
#......
.......
......#
.......
..#....""": 1,
    """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""": 6,
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""": 6,
    """#.###
.##.#
##.##
.#.#.
.##.#""": 5,
    """#######
#######
#######
#######
#######
#######
#######""": 196,
}


def solve(puzzle_input):
    # TODO: write the solution for part 2
    raise NotImplementedError


def test():
    for example, answer in tests.items():
        assert answer == solve(example)
    print("all tests pass")


if __name__ == '__main__':
    test()
    if "PASTE_YOUR_PROGRAM_HERE" in input_1.puzzle_input:
        raise SystemExit("Paste your input into day_3/input_1.py first.")
    print(solve(input_1.puzzle_input))
