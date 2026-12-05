
from shared.aoc_fetch import fetch_day_input
import math

def initialize_grid(input):
    # print(input)
    print("Input length ", len(input))
    INPUT_LENGTH = len(input)
    GRID_SIZE = int(math.sqrt(INPUT_LENGTH))


    grid = []
    col_idx_keep = 0
    for row in range(0, GRID_SIZE):
        row_idx = row*GRID_SIZE
        col_idx = row*GRID_SIZE+GRID_SIZE
        # print((row_idx,col_idx))
        str_row = input[row_idx:col_idx]
        list_row = list(str_row)
        grid.append(list_row)
        col_idx_keep = col_idx

    left_over_row = input[col_idx_keep:]
    if left_over_row:
        grid.append(left_over_row)

    print(input[col_idx_keep:])
    return grid

def format_level_string(level):
    return str(level) + "x" + str(level)

def check_square_for_level(level, row, col, grid):
    GRID_HEIGHT = len(grid)
    GRID_WIDTH = len(grid[row])
    adj_level = level-1 # a 2x2 has level - 1 coordinates (0-based indexing)
    if level + col > GRID_WIDTH or level + row > GRID_HEIGHT: # reduce diagnol checks across the columns width
        return 0
    is_square = '#' == grid[row][col] == grid[row][col+adj_level] == grid[row+adj_level][col] == grid[row+adj_level][col+adj_level]
    # print((row,col), format_level_string(level), is_square)
    return is_square

def discover_squares(grid):
    GRID_HEIGHT = len(grid)
    GRID_WIDTH = len(grid[0])
    PARTIAL_ROW = 0 # this was a 1, maybe not needed?
    g = grid # alias grid
    print("GRID_HEIGHT, GRID_WIDTH ", GRID_HEIGHT, GRID_WIDTH)
    # print(g[0][0],g[0][4],g[4][0],g[4][4])
    square_count = 0
    for row in range(0, GRID_HEIGHT): # 0-4
        for col in range(0, GRID_WIDTH):  # 0-4
                # print(grid[row][col])
            for level in range(2, GRID_HEIGHT + PARTIAL_ROW): # 2-4 level means 2x2, 3x3, 4x4, 5x5 etc...
                square_count += check_square_for_level(level, row, col, grid)

    print("square count ", square_count)
    return square_count
def format_example_cell(raw_grid_string):
    return raw_grid_string.replace('\n', '')

input = fetch_day_input(3)[:]


examples = [
    (1, '#...#...............#...#'),
    (30, '#'*25), 
    (1, format_example_cell(""".#..#
.....
.....
.#..#
.....""")),
    (1, format_example_cell(""".....
.....
.##..
.##..
.....""")),
    (1, format_example_cell("""#.###
.##.#
##.##
.#.#.
.##.#""")),
    (2, format_example_cell("""#..#
.##.
.##.
#..#""")),
    (2, format_example_cell("""#...#
.....
..#.#
.....
#.#.#""")),
    (2, format_example_cell("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""")),
    (2, format_example_cell(""".##..
.##.#
.....
#.##.
..##.""")),
    (5, format_example_cell("""#.#.#
.....
#.#.#
.....
#.#.#""")),
    (368, input.replace('\n', '')), # math.sqrt(INPUT_LENGTH) = 141.4991166050163 it's not a square map
    (12, "................#..............#......................#..........................................#...................#...................#..")
]
ex_1 = examples[0]

# input = examples[0][1]

grid_keep = None
for cnt, grid_input in examples:
    grid = initialize_grid(grid_input)
    grid_keep = grid
    square_count = discover_squares(grid)
    if cnt != square_count:
        print("Not correct! expected vs actual ", cnt, square_count)

grid_keep