import input_1

# Example input from the puzzle, and its expected answer.
test_puzzle_input = """PASTE_EXAMPLE_HERE"""

tests = {
}


def solve(puzzle_input):
    # TODO: write the solution for part 1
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
