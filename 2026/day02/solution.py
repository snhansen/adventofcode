from collections import Counter
from itertools import permutations

with open("input") as f:
    program = f.read().strip()


def get_dist(program):
    wayps = "roygbv"
    dist, pos = 0, 0
    for c in program:
        new_pos = wayps.index(c)
        if new_pos > pos:
            dist += new_pos - pos
        else:
            dist += len(wayps) - pos + new_pos
        pos = new_pos

    return(dist)


# Part 1
print(get_dist(program))

# Part 2
chars = Counter(program)

m = 0
for order in permutations(set(program)):
    s = ''.join(c * chars[c] for c in order)
    score = get_dist(s)
    m = max(m, get_dist(s))
    
print(m)