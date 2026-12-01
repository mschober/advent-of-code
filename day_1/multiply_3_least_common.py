from shared.aoc_fetch import fetch_day_input
import math

lines = [ int(x) for x in fetch_day_input(1).splitlines() ]

freq = {}
bottom_3_keys = []
# lines = [1, 3, 3, 6, 6, 5, 5, 5]
for l in lines:
    freq[l] = freq.get(l, 0) + 1

min_tuples = sorted(freq.items(), key=lambda kv: kv[1])
min_keys = [ k for k,v in min_tuples ][:3]
print(min_keys)
print(math.prod(min_keys))