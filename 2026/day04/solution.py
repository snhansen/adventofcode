from itertools import count

with open("input") as f:
    inp = f.read().strip()


def pattern_length(code):
    for n in count(1):
        if all(len(set(code[j] for j in range(i, len(code), n) if code[j] != "?")) <= 1 for i in range(n)):
            return n

# Part 1
codes = inp.split("\n")
print(sum(map(pattern_length, codes)))

# Part 2
code = inp.replace("\n", "")
print(pattern_length(code))