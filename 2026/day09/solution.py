from collections import defaultdict, deque

with open("input") as f:
    inp = f.read().strip().split("\n")

xmax, ymax = len(inp[0]), len(inp)
obstrs = set()
traces = {}
for y, line in enumerate(inp):
    for x, c in enumerate(line):
        if c == "#":
            obstrs.add(x + y*1j)
        else:
            traces[x + y*1j] = c


for x in range(-1, xmax + 1):
    obstrs.add(x - 1j)
    obstrs.add(x + ymax*1j)

for y in range(-1, ymax + 1):
    obstrs.add(-1 + y*1j)
    obstrs.add(xmax + y*1j)


candidates = defaultdict(lambda: frozenset({"|", "-", "F", "7", "L", "J"}))

for p in obstrs:
    candidates[p - 1 ] -= {"-", "F", "L"}
    candidates[p + 1 ] -= {"-", "7", "J"}
    candidates[p - 1j] -= {"|", "7", "F"}
    candidates[p + 1j] -= {"|", "L", "J"}

def update_candidates(traces, candidates, repaired):
    # Given we have repaired some of the traces, we need to update
    # the candidate lists, but only the neighboring traces are affected.
    for p in repaired:
        c = traces[p]
        if c == "|":
            candidates[p - 1j] &= {"|", "F", "7"}
            candidates[p + 1j] &= {"|", "L", "J"}
            candidates[p - 1 ] -= {"-", "F", "L"}
            candidates[p + 1 ] -= {"-", "7", "J"}
        elif c == "-":
            candidates[p - 1 ] &= {"-", "F", "L"}
            candidates[p + 1 ] &= {"-", "7", "J"}
            candidates[p - 1j] -= {"|", "7", "F"}
            candidates[p + 1j] -= {"|", "L", "J"}
        elif c == "F":
            candidates[p + 1 ] &= {"-", "7", "J"}
            candidates[p + 1j] &= {"|", "L", "J"}
            candidates[p - 1j] -= {"|", "F", "7"}
            candidates[p - 1 ] -= {"-", "F", "L"}
        elif c == "7":
            candidates[p - 1 ] &= {"-", "F", "L"}
            candidates[p + 1j] &= {"|", "L", "J"}
            candidates[p - 1j] -= {"|", "F", "7"}
            candidates[p + 1 ] -= {"-", "7", "J"}
        elif c == "L":
            candidates[p - 1j] &= {"|", "F", "7"}
            candidates[p + 1 ] &= {"-", "7", "J"}
            candidates[p - 1 ] -= {"-", "F", "L"}
            candidates[p + 1j] -= {"|", "L", "J"}
        elif c == "J":
            candidates[p - 1j] &= {"|", "F", "7"}
            candidates[p - 1 ] &= {"-", "F", "L"}
            candidates[p + 1 ] -= {"-", "7", "J"}
            candidates[p + 1j] -= {"|", "L", "J"}


def update_traces(traces, candidates, repaired):
    # Given we have repaired some of the traces (and updated their candidate lists)
    # we are ready to see if can repair new traces. 
    # Only neighboring traces have changed their candidate lists, so we only need to
    # consider them.
    # We return the list of newly repaired traces or None if the board has become
    # invalid.
    new_repaired = []
    for p in repaired:
        for dp in (-1, 1, -1j, 1j):
            np = p + dp
            if np not in traces:
                continue
            c = traces[np]
            if c != ".":
                continue
            cands = candidates[np]
            if not cands:
                # no eligible candidates, i.e. board is invalid.
                return None
            if len(cands) == 1:
                # only one eligible candidate, so we repair.
                traces[np] = next(iter(cands))
                new_repaired.append(np)
    return new_repaired


def make_board(traces, candidates, repaired):
    # Repairs traces until nothing is left to be repaired.
    # Returns the list of repaired traces or None if the board
    # has become invalid.
    all_repaired = list(repaired)
    while repaired:
        update_candidates(traces, candidates, repaired)
        repaired = update_traces(traces, candidates, repaired)
        if repaired is None:
            return None
        all_repaired += repaired
    return all_repaired


def repair_time():
    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return sum(times[c]*(1 + 1000*int(p.real) + int(p.imag)) for p, c in traces.items() if c!= ".")



dirs = {"|": {-1j: -1j, 1j: 1j}, "-": {1: 1, -1: -1}, "F": {-1j: 1, -1: 1j}, "7": {-1j: -1, 1: 1j}, "L": {1j: 1, -1: -1j}, "J": {1j: -1, 1: -1j}}


def short_loop(traces, repaired):
    # check if a loop through a newly fixed cell doesn't include all traces
    seen = set()
    for s in repaired:
        p = s
        dp = next(iter(dirs[traces[s]]))
        loop = {p}
        while True:
            seen.add(p)
            dp = dirs[traces[p]][dp]
            p += dp
            loop.add(p)
            if p == s:
                if len(loop) < len(traces):
                    return True
            if traces[p] == "." or p in seen:
                break
    return False


# Part 1
# We repair all the traces that have exactly one candidate.
repaired = []
for p, c in traces.items():
    if c == ".":
        cands = candidates[p]
        if len(cands) == 1:
            traces[p] = next(iter(cands))
    if traces[p] != ".":
        repaired.append(p)

repaired = make_board(traces, candidates, repaired)
print(repair_time())

# Part 2
q = deque([(traces, candidates)])
seen = {"".join(traces.values())}
while q:
    traces, candidates = q.popleft()
    p = next((p for p, c in traces.items() if c == "."), None)
    if p is None:
        break
    for cand in candidates[p]:
        new_traces = dict(traces)
        new_candidates = candidates.copy()
        new_traces[p] = cand
        new_candidates[p] = frozenset({cand})
        repaired = make_board(new_traces, new_candidates, [p])
        if repaired is None or short_loop(new_traces, repaired):
            continue
        key = "".join(new_traces.values())
        if key not in seen:
            seen.add(key)
            q.append((new_traces, new_candidates))

print(repair_time())