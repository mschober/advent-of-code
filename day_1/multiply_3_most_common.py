from shared.aoc_fetch import fetch_day_input
import math

lines = [ int(x) for x in fetch_day_input(1).splitlines()]

freq = {}
top_3_keys = []
for l in lines:
    # print(l)
    freq[l] = freq.get(l, 0) + 1 # freq.get(l,0) initializes the count to 0 if l is not yet in freq
    curr_val = freq[l]
    if len(top_3_keys) < 3:
        top_3_keys.append(l)
        top_3_keys = sorted(top_3_keys, key=lambda x: freq[x], reverse=True)

    smallest_top = top_3_keys.pop()
    if curr_val > freq[smallest_top]:
        top_3_keys.append(l)
    else:
        top_3_keys.append(smallest_top)
    top_3_keys = sorted(top_3_keys, key=lambda x: freq[x], reverse=True)

print(top_3_keys)
print(math.prod(top_3_keys))
