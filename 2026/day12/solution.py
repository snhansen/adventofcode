import re
from collections import deque, defaultdict
from heapq import heappop, heappush
from itertools import count

with open("input") as f:
    inp = f.read().strip().split("\n\n\n")


rooms = {}
for part in inp:
    name, recursive, mundane = part.split("\n\n")
    name = re.search(r'"(.*?)"', name).group(1)
    recursive = {x + y*1j: c for y, line in enumerate(recursive.split("\n")) for x, c in enumerate(line)}
    mundane = {x + y*1j: c for y, line in enumerate(mundane.split("\n")) for x, c in enumerate(line)}
    rooms[name] = {"recursive": recursive, "mundane": mundane}


size = int(max(p.real for p in rooms["T"]["mundane"])) + 1
mid = (size - 1) // 2
entries = {mid: "U", mid*1j: "L", mid+2*mid*1j: "D", 2*mid+mid*1j: "R"}
entries_rev = {y: x for x, y in entries.items()}
            

def get_mundane_dist(room, p1, p2):
    assert room[p1] == "." and room[p2] == "."
    q = deque([(p1, 0)])
    seen = set()
    while q:
        p, dist = q.popleft()
        if p == p2:
            return dist
        if p in seen:
            continue
        seen.add(p)
        for dp in (-1, 1, -1j, 1j):
            if p + dp in room and room[p + dp] == ".":
                q.append((p + dp, dist + 1))
    return None

mundane_dist = defaultdict(lambda: defaultdict(dict))
for name in rooms:
    room = rooms[name]["mundane"]
    for p1 in entries:
        for p2 in set(entries) - {p1}:
            dist = get_mundane_dist(room, p1, p2)
            if dist is not None:
                mundane_dist[name][entries[p1]][entries[p2]] = dist


def get_recursive_dist(name, dist_map, p_start, pos_start, p_end, pos_end):
    move = {"L": -1, "R": 1, "U": -1j, "D": 1j}
    opposite_pos = {"U": "D", "D": "U", "L": "R", "R": "L"}
    room = rooms[name]["recursive"]
    best_dists = defaultdict(lambda: float("inf"))
    tie = count()
    q = [(0, next(tie), pos_start, p_start)]

    def push(dist, pos, p):
        if dist < best_dists[p, pos]:
            best_dists[p, pos] = dist
            heappush(q, (dist, next(tie), pos, p))

    while q:
        dist, _, pos, p = heappop(q)
        if p == p_end and pos == pos_end:
            return dist
        for opos, d_dist in dist_map[room[p]][pos].items():
            if opos == pos:
                continue
            push(dist + d_dist, opos, p)  # move within the same tile
            new_p = p + move[opos]
            if new_p in room:             # move to the next tile
                push(dist + d_dist + 1, opposite_pos[opos], new_p)

    return None


dist_map = mundane_dist
for _ in range(9):
    new_dist_map = defaultdict(lambda: defaultdict(dict))
    for name in rooms:
        for pos1 in entries_rev:
            for pos2 in set(entries_rev) - {p2}:
                dist = get_recursive_dist(name, dist_map, entries_rev[pos1], pos1, entries_rev[pos2], pos2)
                if dist is not None:
                    new_dist_map[name][pos1][pos2] = dist
    dist_map = new_dist_map

print(dist_map["T"]["L"]["R"])