from shared.aoc_fetch import fetch_day_input
import math
instructions = list(fetch_day_input(2).splitlines()[0])
instructions.insert(0, 'r')
WORD_REF = 'roygbv'
WORD_LEN = len(WORD_REF)

def get_index(letter):
    return WORD_REF.find(letter)

def calc_single_route(letter_start, letter_end): 
    start = get_index(letter_start)
    end = get_index(letter_end)
    dist = (end - start) % WORD_LEN #find the distance but wrap
    if dist == 0: # start and end match
        return dist + WORD_LEN
    else:
        return dist


# instructions = list('rvvvvvv')

final_sum = []
while(instructions):
    start_letter = instructions.pop(0)
    if(not instructions):
        break
    end_letter = instructions.pop(0)
    dist = calc_single_route(start_letter, end_letter)
    start_letter = end_letter
    instructions.insert(0, start_letter)
    final_sum.append(dist)

print(sum(final_sum))




# print(calc_single_route('r', 'v'))
# print(calc_single_route('r', 'r'))
# print(calc_single_route('o', 'o'))
# print(calc_single_route('o', 'r'))
# print(calc_single_route('g', 'r')) # 3

# print(instructions)

