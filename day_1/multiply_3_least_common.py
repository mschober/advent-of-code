from shared.aoc_fetch import fetch_day_input
import math

lines = [ int(x) for x in fetch_day_input(1).splitlines() ]

freq = {}
min_values = []
min_tuple = None
# lines = [1, 3, 3, 6, 6, 5, 5, 5]
for l in lines:
    freq[l] = freq.get(l, 0) + 1
    curr_val = freq[l]

    if not min_values:
        min_values.append((l, curr_val))

    min_value = min(min_values, key=lambda kv: kv[1])
    if(curr_val < min_value[1]):
        min_values.remove(min_value)
        min_values.append((l, curr_val))


min_tuples = sorted(freq.items(), key=lambda kv: kv[1])
min_keys = [ k for k,v in min_tuples ][:3]
print(min_values)
print(min_keys)
print(math.prod(min_keys))