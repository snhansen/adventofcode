from collections import Counter
from math import prod

with open("input") as f:
    inp = f.read().strip().split("\n")


nums = map(int, inp)
counts = Counter(nums)
counts = sorted(counts, key = counts.get)

# Part 1
print(prod(counts[-3:]))

# Part 2
print(prod(counts[:3]))