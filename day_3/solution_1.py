import input_1
from linear_formulas import *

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
..#...#""": 2,""".##..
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

"""
0,0   <-4->      0,4



4,0             4,4
"""


def can_square(focus_point:Point, matrix):
    # does the row the focus point is on have another point after it
    top_line_points = [point for point in matrix if point.x == focus_point.x and point.y > focus_point.y]
    square_count = 0
    for point in top_line_points:
        square = SquareFromTopLine(focus_point, point)
        expect_pts = square.get_points()
        can_square = all([(expected_pt in matrix) for expected_pt in expect_pts])
        if can_square:
            square_count = square_count + 1
                
    return square_count    

def solve(puzzle_input):
    matrix = [[line for line in lines] for lines in puzzle_input.split('\n')]    
    new_matrix = {}
    current_row = 0
    square_count = 0
    for row in matrix:
        current_column = 0
        for value in row:
            new_matrix[Point(current_row, current_column)] = value
            current_column = current_column + 1
        current_row = current_row + 1
    
    trees = [point for point, value in new_matrix.items() if value == '#']
    tree_set = set(trees)
    for tree in tree_set:
        square_count = square_count + can_square(tree, tree_set) 
    return square_count

def test():
    for example, answer in tests.items():
        # breakpoint()
        found = solve(example)
        # print(answer)
        # print(found)
        # breakpoint()
        assert answer == found
    print("all tests pass")


if __name__ == '__main__':
    # test()
    if "PASTE_YOUR_PROGRAM_HERE" in input_1.puzzle_input:
        raise SystemExit("Paste your input into day_3/input_1.py first.")
    print(solve(input_1.puzzle_input))
    
