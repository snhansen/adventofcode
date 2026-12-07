import re
from z3 import *

with open("input") as f:
    inp = f.read().strip().split("\n")

# Part 1 and 2
locations = set.union(*[set(re.findall("[A-Z]+", line)) for line in inp])

# We have to use Real() instead of Int() as apparently some of the coordinates 
# aren't integer valued...
xs = {loc: Real(f"x{i}") for i, loc in enumerate(locations)}
ys = {loc: Real(f"y{i}") for i, loc in enumerate(locations)}
solver = Solver()

for line in inp:
    lhs, *rest = re.findall("[A-Z]+", line)
    nums = list(map(int, re.findall(r"-?\d+", line)))
    if "at" in line:
       solver.add(xs[lhs] == nums[0])
       solver.add(ys[lhs] == nums[1])
    elif "from" in line:
        rhs = rest[0]
        solver.add(xs[lhs] == nums[0] + xs[rhs])
        solver.add(ys[lhs] == nums[1] + ys[rhs])
    elif "between" in line:
        rhs1, rhs2 = rest
        solver.add(2*xs[lhs] == xs[rhs1] + xs[rhs2])
        solver.add(2*ys[lhs] == ys[rhs1] + ys[rhs2])

if solver.check() == sat:
    model = solver.model()
    for loc in ["SHOVEL", "X"]:
        print(f"{loc}: {model[xs[loc]]},{model[ys[loc]]}")