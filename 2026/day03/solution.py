with open("input") as f:
    inp = f.read().strip().split("\n")


trees = {(x, y) for y, line in enumerate(inp) for x, c in enumerate(line) if c == "#"}
xmax = max({x for x, _ in trees})
ymax = max({y for _, y in trees})

# Part 1
print(sum(
    all(p in trees for p in [
        (x, y + di),
        (x + di, y),
        (x + di, y + di),
    ])
    for x, y in trees
    for di in range(1, min(xmax - x, ymax - y) + 1)
))

# Part 2
print(sum(
    all(p in trees for p in [
        (x + dx, y + dy),
        (x - dy, y + dx),
        (x + dx - dy, y + dy + dx),
    ])
    for x, y in trees
    for dx in range(xmax - x + 1)
    for dy in range(1, ymax - y + 1)
))