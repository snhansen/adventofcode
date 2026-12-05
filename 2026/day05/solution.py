from itertools import product
from collections import deque


def append(n, m):
    if len(str(n)) == 4:
        return n
    res = "" if n == 0 else str(n)
    return int(str(n) + str(m))


def multiply(n, m):
    res = n*m
    if len(str(res)) > 4:
        return n
    return res


def octal(n):
    res = format(n, "o")
    if len(res)> 4:
        return n
    return int(res)

    
def division(n, m):
    return n // m


def remove(n):
    res = str(n)[:-1]
    res = int(res) if res else 0
    return res


def replace(n, a, b):
    return int(str(n).replace(a, b))


def press_button(n, b):
    #[/3] [*9] [9] [*7] [bksp] [oct] [0->3] [1->9] [7]
    if b == 0:
        return division(n, 3)
    if b == 1:
        return multiply(n, 9)
    if b == 2:
        return append(n, 9)
    if b == 3:
        return multiply(n, 7)
    if b == 4:
        return remove(n)
    if b == 5:
        return octal(n)
    if b == 6:
        return replace(n, "0", "3")
    if b == 7:
        return replace(n, "1", "9")
    if b == 8:
        return append(n, 7)


# Part 1
seen = set()
for a, b, c in product(range(9), repeat = 3):
    res = 0
    res = press_button(res, a)
    res = press_button(res, b)
    res = press_button(res, c)
    seen.add(res)

print(sum(seen))

# Part 2
q = deque([0])
seen = set()
while q:
    n = q.popleft()
    if n in seen:
        continue
    seen.add(n)
    for b in range(9):
        q.append(press_button(n, b))

print(sum(seen))