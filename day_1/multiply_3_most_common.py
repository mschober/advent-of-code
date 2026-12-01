from shared.aoc_fetch import fetch_day_input
import math

lines = [ int(x) for x in fetch_day_input(1).splitlines()]

freq = {}
for l in lines:
    freq[l] = freq.get(l, 0) + 1 # freq.get(l,0) initializes the count to 0 if l is not yet in freq

biggest_three_entries = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:3]

top_3 = [k for k,v in biggest_three_entries]
print(top_3)
print(math.prod(top_3))
