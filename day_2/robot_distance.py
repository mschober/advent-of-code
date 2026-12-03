from shared.aoc_fetch import fetch_day_input
import math
instructions = list(fetch_day_input(2).splitlines()[0])
# instructions.insert(0, 'r')

WORD_REF = 'roygbv'
WORD_LEN = len(WORD_REF)

def get_index(letter):
    return WORD_REF.find(letter)

def calc_single_route(letter_start, letter_end):
    mod_dist = (get_index(letter_end) - get_index(letter_start)) % WORD_LEN
    return mod_dist if mod_dist > 0 else mod_dist + WORD_LEN

def max_dist(start_letter, mapping):
    distances = [ ( c, calc_single_route(start_letter, c) ) for c in mapping.keys() ]
    return max(distances, key=lambda kv: kv[1])

def max_dist_route(start_letter, mapping, final_sum=0):
    print("max_dist_route ", start_letter, len(mapping.keys()), final_sum)
    if len(mapping.keys()) < 1:
        return final_sum

    max_d = max_dist(start_letter, mapping)
    c = max_d[0]
    l = mapping.pop(c, None)

    if l:
        final_sum += calculate_route(l)
        final_sum += calc_single_route(start_letter, c)

    return max_dist_route(c, mapping, final_sum)

def bucketed_instructions(instructions):
    mapping = {}

    for c in instructions:
        mapping.setdefault(c, []).append(c)

    return mapping

def calculate_route(instructions):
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

    return sum(final_sum)


# instructions = list('groovyyoyo')
print(max_dist_route('r', bucketed_instructions(instructions)))
