from math import ceil


def f(x):
    P = 15 <= x <= 40
    Q = 35 <= x <= 60
    A = a1 <= x <= a2

    return not ((not Q or P) and A)


ox = [dx for x in (15, 35, 40, 60) for dx in (x - 0.01, x, x + 0.01)]

m = []

for a1 in ox:
    for a2 in ox:
        if a1 < a2 and all(f(x) for x in ox):
            m.append(a2 - a1)

print(ceil(max(m)))
