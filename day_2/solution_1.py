import input_1

# The waypoint colour pattern: fixed by the puzzle, repeats every 6 waypoints.
test_puzzle_input = "roygbv"

tests = {
    "obbvb": 16,
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35,
}

def find_moves(waypoints, puzzle_input):
    # puzzle_input here is the colour pattern, e.g. "roygbv"
    position = 0  # absolute waypoint index the robot is standing on
    total = 0
    for point in waypoints:
        current = position % len(puzzle_input)
        target = puzzle_input.index(point)
        # distance to the next waypoint of this colour; 0 means a full cycle (6)
        distance = (target - current) % len(puzzle_input) or len(puzzle_input)
        position += distance
        total += distance
    return total



def test():
    for waypoints, answer in tests.items():
        assert answer == find_moves(waypoints, test_puzzle_input)
    print("all tests pass")



if __name__ == '__main__':
    test()
    print(find_moves(input_1.puzzle_input, test_puzzle_input))
