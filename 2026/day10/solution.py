from collections import deque
import heapq
from math import prod


with open("input") as f:
    inp = f.read().strip().split("\n\n")

regions = []
for part in inp:
    paths = set()
    robots = set()
    shelters = set()
    for y, line in enumerate(part.split("\n")):
        for x, c in enumerate(line):
            p = x + y*1j
            if c != "#":
                paths.add(p)
            if c == "@":
                robots.add(p)
            elif c == "S":
                shelters.add(p)
    regions.append((robots, shelters, paths))


# Part 1
def find_shelter(robot, shelters, paths):
    q = deque([(robot, 0)])
    seen = set()
    while q:
        p, dist = q.popleft()
        if p in shelters:
            return dist
        if p in seen:
            continue
        seen.add(p)
        for dp in (-1, 1, -1j, 1j):
            if p + dp in paths:
                q.append((p + dp, dist + 1))

print(prod(sum(find_shelter(robot, shelters, paths) for robot in robots)
           for robots, shelters, paths in regions))

# Part 2
def shelter_distances(shelters, paths):
    # Creates a dictionary of distances from all paths
    # to the nearest shelter.
    dists = {p: 0 for p in shelters}
    q = deque(shelters)
    while q:
        p = q.popleft()
        for dp in (-1, 1, -1j, 1j):
            np = p + dp
            if np in paths and np not in dists:
                dists[np] = dists[p] + 1
                q.append(np)
    return dists


def find_shelters(robots, shelters, paths):
    # A*
    dists = shelter_distances(shelters, paths)

    def h(robots):
        # Our heuristic is just the maximum distance it takes for any 
        # of the robots to reach its shelter. This must be admissible.
        return max(dists[p] for p in robots)

    start = tuple(robots)
    q = [(h(start), 0, i := 0, start)]
    seen = set()
    while q:
        _, dist, _, ps = heapq.heappop(q)
        if all(p in shelters for p in ps):
            return dist
        if ps in seen:
            continue
        seen.add(ps)
        for dp in (-1, 1, -1j, 1j):
            new_ps = tuple(np if (np := p + dp) in paths else p for p in ps)
            if new_ps == ps:
                continue
            heapq.heappush(q, (dist + 1 + h(new_ps), dist + 1, i:= i + 1, new_ps))


print(prod(find_shelters(*region) for region in regions))