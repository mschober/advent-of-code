from shared.aoc_fetch import fetch_day_input
import math

input = fetch_day_input(3)[:25]

examples = [
    (1, '#...#...............#...#')
]
ex_1 = examples[0]

# input = ex_1[1]

# print(input)
print(len(input))
INPUT_LENGTH = len(input)
GRID_SIZE = int(math.sqrt(INPUT_LENGTH))


grid = []
for row in range(0, GRID_SIZE):
    row_idx = row*GRID_SIZE
    col_idx = row*GRID_SIZE+GRID_SIZE
    print((row_idx,col_idx))
    str_row = input[row_idx:col_idx]
    list_row = list(str_row)
    grid.append(list_row)

g = grid
print(g[0][0],g[0][4],g[4][0],g[4][4])
