from shared.aoc_fetch import fetch_day_input
import math

input = fetch_day_input(3)[:]

examples = [
    (1, '#...#...............#...#'),
    (30, '#'*25)
]
ex_1 = examples[0]

# input = examples[0][1]


def initialize_grid(input):
    # print(input)
    print(len(input))
    INPUT_LENGTH = len(input)
    GRID_SIZE = int(math.sqrt(INPUT_LENGTH))


    grid = []
    for row in range(0, GRID_SIZE):
        row_idx = row*GRID_SIZE
        col_idx = row*GRID_SIZE+GRID_SIZE
        # print((row_idx,col_idx))
        str_row = input[row_idx:col_idx]
        list_row = list(str_row)
        grid.append(list_row)
    return grid

grid = initialize_grid(input)

def format_level_string(level):
    return str(level) + "x" + str(level)

def check_square_for_level(level, row, col, grid):
    GRID_SIZE = len(grid)
    adj_level = level-1
    if level + col > GRID_SIZE or level + row > GRID_SIZE:
        return 0
    is_square = '#' == grid[row][col] == grid[row][col+adj_level] == grid[row+adj_level][col] == grid[row+adj_level][col+adj_level]
    # print((row,col), format_level_string(level), is_square)
    return is_square

def discover_squares(grid):
    GRID_SIZE = len(grid)
    g = grid # alias grid
    # print(g[0][0],g[0][4],g[4][0],g[4][4])
    square_count = 0
    for row in range(0, GRID_SIZE):
        for col in range(0, GRID_SIZE):
                # print(grid[row][col])
            for level in range(2, GRID_SIZE+1):
                square_count += check_square_for_level(level, row, col, grid)

    print("square count ", square_count)

discover_squares(grid)