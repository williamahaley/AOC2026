import input_1

# The waypoint colour pattern: fixed by the puzzle, repeats every 6 waypoints.
test_puzzle_input = "roygbv"

# Example programs from the part 2 question, with their expected totals.
tests = {
    "rybryb": 32,
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
}


def find_max_distance(program, path):
    # TODO: rearrange the colours in `program` (Elves' trick) and return the total distance.
    raise NotImplementedError


def test():
    for program, answer in tests.items():
        assert answer == find_max_distance(program, test_puzzle_input)
    print("all tests pass")


if __name__ == '__main__':
    test()
    print(find_max_distance(input_1.puzzle_input, test_puzzle_input))
