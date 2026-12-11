import input_1

# Example maps from the part 1 question, with their expected square counts.
tests = {
    """#...#
.....
.....
.....
#...#""": 1,
    """.#..#
.....
.....
.#..#
.....""": 1,
    """.....
.....
.##..
.##..
.....""": 1,
    """#.###
.##.#
##.##
.#.#.
.##.#""": 1,
    """#..#
.##.
.##.
#..#""": 2,
    """#...#
.....
..#.#
.....
#.#.#""": 2,
    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""": 2,
    """.##..
.##.#
.....
#.##.
..##.""": 2,
    """#.#.#
.....
#.#.#
.....
#.#.#""": 5,
    """#####
#####
#####
#####
#####""": 30,
}


def solve(puzzle_input):
    matrix = [[line for line in lines] for lines in puzzle_input.split('\n')]
    print(matrix)
    breakpoint()


def test():
    for example, answer in tests.items():
        assert answer == solve(example)
    print("all tests pass")


if __name__ == '__main__':
    test()
    if "PASTE_YOUR_PROGRAM_HERE" in input_1.puzzle_input:
        raise SystemExit("Paste your input into day_3/input_1.py first.")
    print(solve(input_1.puzzle_input))
