import networkx as nx
from collections import deque


with open("input") as f:
    inp = f.read().strip().split("\n")


g = nx.Graph()
for line in inp:
    left_node, right_nodes = line.split("-")
    right_nodes = right_nodes.split(",")
    for right_node in right_nodes:
        g.add_edge(int(left_node), int(right_node))


def dist_to_edge(node):
    q = deque([(0, node)])
    seen = set()
    while q:
        dist, node = q.popleft()
        neighbors = list(g.neighbors(node))
        if len(neighbors) < 4:
            return dist
        if node in seen:
            continue
        seen.add(node)
        for neighbor in neighbors:
            q.append((dist + 1, neighbor))


# Part 1
print(max(g.nodes(), key = dist_to_edge))

# Part 2
def get_points(p, r):
    res = set()
    for i in range(r):
        res.add(p + (r - i) + i*1j)
        res.add(p - i + (r - i)*1j)
        res.add(p + (i - r) - i*1j)
        res.add(p + i + (i - r)*1j)
    return res


coords = {1: 47 + 30*1j, 2: 29 + 59*1j, 3: 56 + 35*1j}
q = deque(g.nodes())
while q:
    node = q.popleft()
    if node in coords:
        continue
    res = None
    for other, p in coords.items():
        candidates = get_points(p, nx.shortest_path_length(g, node, other))
        res = candidates if res is None else res & candidates
        if len(res) == 1:
            coords[node] = res.pop()
            break
    else:
        q.append(node)


p = coords[2026]
print(f"{int(p.real)},{int(p.imag)}")