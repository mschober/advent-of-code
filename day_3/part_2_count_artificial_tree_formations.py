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
        str_row = input[row_idx:col_idx]
        list_row = list(str_row)
        grid.append(list_row)
        col_idx_keep = col_idx

    left_over_row = input[col_idx_keep:]
    if left_over_row:
        grid.append(left_over_row)
        print(left_over_row)

    return grid

def format_level_string(level):
    return str(level) + "x" + str(level)

def check_square_for_level(level, row, col, grid):
    GRID_HEIGHT = len(grid)
    GRID_WIDTH = len(grid[row])
    adj_level = level-1 # a 2x2 (level=2) has coordiantes [(0,0),(0,1),(1,1),(1,0)]
    if level + col > GRID_WIDTH or level + row > GRID_HEIGHT: # reduce as progressing diaganols decrease
        return 0
    tl = grid[row][col]
    tr = grid[row][col+adj_level]
    br = grid[row+adj_level][col]
    bl = grid[row+adj_level][col+adj_level]
    is_square = '#' == tl == tr == br == bl
    # print((row,col), format_level_string(level), is_square)
    return is_square

def check_rotation_for_level(level, rot, row, col, grid):
    GRID_WIDTH = len(grid[row])
    adj_level = level-1
    # print("level, rotation ", level, rot) 
    if level < 3:
        return 0
    if rot == 0 or rot == GRID_WIDTH - 1: #skip origin rotation and full rotation
        # print("Should need to skip rotations")
        return 0

    
    def check_bounds(xy, label):
        is_oob = xy[0] < 0 or xy[0] >= GRID_WIDTH or xy[1] < 0 or xy[1] >= GRID_WIDTH
        if is_oob:
            # print(label + " oob ", xy)
            pass
        return is_oob

    ri = (row, col+rot)
    di = (row+rot, col+adj_level)
    li = (row+adj_level, col+adj_level-rot)
    ui = (row+adj_level-rot, col)

    # ri = (row, col)
    # di = (row, col+adj_level)
    # li = (row+adj_level, col+adj_level)
    # ui = (row+adj_level, col)

    # print("ri ", ri)
    # print("di ", di)
    # print("li ", li)
    # print("ui ", ui)

    cb = check_bounds
    if cb(ri, "ri") or cb(di, "di") or cb(li, "li") or cb(ui, "ui"):
        return 0

    right = grid[ri[0]][ri[1]]
    down  = grid[di[0]][di[1]]
    left  = grid[li[0]][li[1]]
    up    = grid[ui[0]][ui[1]]

    # print("right, down, left, up ", right, down, left, up)
    is_square = '#' == right == down == left == up
    # print("is_square ", is_square)

    return is_square

def discover_squares(grid):
    GRID_HEIGHT = len(grid)
    GRID_WIDTH = len(grid[0])
    MIN_LEVEL = 2
    MAX_LEVEL = GRID_HEIGHT+1 # +1 maybe not needed
    MIN_ROTATION = 1
    MAX_ROTATION = GRID_WIDTH # 5x5 (level=5) would rotate 3 times, origin and full rotation are covered and excluded

    g = grid # alias grid
    square_count = 0
    # print("grid")
    # print_grid(grid)
    for row in range(0, GRID_HEIGHT):
        for col in range(0, GRID_WIDTH):
            for level in range(MIN_LEVEL, MAX_LEVEL):
                square_count += check_square_for_level(level, row, col, grid)
                # print("min_r, max_r, g_w, row, col", MIN_ROTATION, MAX_ROTATION, GRID_WIDTH, row, col)
                if row == col == 0:
                    for rotation in range(MIN_ROTATION, MAX_ROTATION):
                        square_count += check_rotation_for_level(level, rotation, row, col, grid)

    print("square count ", square_count)
    return square_count

def format_example_cell(raw_grid_string):
    return raw_grid_string.replace('\n', '')

def print_grid(grid, MAX_WIDTH=100, MAX_HEIGHT=20):
    for row in grid[:MAX_HEIGHT]:
        print("".join(row[:MAX_WIDTH]))


def print_level(level, grid): 
    print_grid(grid, MAX_WIDTH=level+1, MAX_HEIGHT=level+1)

input = fetch_day_input(3)[:]


examples_part_1 = [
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
    (82, input.replace('\n', '')), # math.sqrt(INPUT_LENGTH) = 141.4991166050163 it's not a square map
    (12, "................#..............#......................#..........................................#...................#...................#..")
]

examples = [
#     (1, """.#...
# ....#
# .....
# #....
# ...#.""")
    # (369, input)sd
#     (1, """.#.
# #.#
# .#."""),
#     (1, """..#..
# .....
# #...#
# .....
# ..#.."""),
    (1, """.#...
....#
.....
#....
...#."""),
    (1, """..#..
.....
#...#
.....
..#.."""),
    (1, """....#..
.......
#......
.......
......#
.......
..#...."""),
    (6, """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""),
    (6, """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""),
    (5, """#.###
.##.#
##.##
.#.#.
.##.#"""),
    (196, """#######
#######
#######
#######
#######
#######
#######""")
]

input = examples[0][1]

grid_keep = None
for cnt, grid_input in examples:
    grid = initialize_grid(format_example_cell(grid_input))
    grid_keep = grid
    square_count = discover_squares(grid)
    if cnt != square_count:
        print("Not correct! expected vs actual ", cnt, square_count)

grid