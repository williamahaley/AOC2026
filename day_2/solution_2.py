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
    distance_traveled = 0
    step = 1
    position = 0
    while program: 
        try:
            distances = [(letter, (path*2).index(letter, position + 1)) for letter in program]
        except Exception as e:
            break
        max_point = ('a', 0)
        for d_point in distances:
            if d_point[1] > max_point[1]:
                max_point = d_point
        distance_traveled = distance_traveled + max_point[1] - position
        position = max_point[1] % len(path)
        # print(program, max_point)
        # breakpoint()
        program = program.replace(max_point[0], '', 1)        
    return distance_traveled
    


def test():
    for program, answer in tests.items():
        assert answer == find_max_distance(program, test_puzzle_input)
        print(find_max_distance(program, test_puzzle_input))
    print("all tests pass")


if __name__ == '__main__':
    test()
