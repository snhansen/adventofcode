import re
with open("input") as f:
    inp = f.read().strip().split("\n")


# Part 1
acc = 2026
for line in inp:
    expr, *cond = line.split(" if ")
    if not cond or eval(cond[0]):
        exec(expr)

print(acc)

# Part 2
def solve_simple(s, interval):
    _, rhs = s.split(" = ")
    x = next(map(int, re.findall(r"-?\d+", s)))
    return sorted([x - y if " - " in rhs else y - x for y in interval])


def solve_conditional(s, interval):    
    expr, condition = s.split(" if ")
    new_intervals = []
    res = solve_simple(expr, interval)
    val = next(map(int, re.findall(r"-?\d+", condition)))
    if ">" in condition:
        res[0] = max(res[0], val + 1)
    elif "<" in condition:
        res[1] = min(res[1], val - 1)
    if res[0] <= res[1]:
        new_intervals.append(res)
    res = interval
    if ">" in condition:
        res[1] = min(res[1], val)
    elif "<" in condition:
        res[0] = max(res[0], val)
    if res[0] <= res[1]:
        new_intervals.append(res)
    return new_intervals

                
def merge_intervals(intervals):
    intervals = sorted(intervals, key = lambda x: x[0])
    merged = [intervals[0][:]]

    for l, u in intervals[1:]:
        last_l, last_u = merged[-1]

        if l <= last_u + 1:
            merged[-1][1] = max(last_u, u)
        else:
            merged.append([l, u])
    return merged
  

intervals = [[2026, 2026]]
for line in inp[::-1]:
    new_intervals = []
    if "if" in line:
        for interval in intervals:
            new_intervals += solve_conditional(line, interval)
    else:
        new_intervals = [solve_simple(line, interval) for interval in intervals]
    intervals = merge_intervals(new_intervals)

print(sum(u - l + 1 for l, u in intervals))