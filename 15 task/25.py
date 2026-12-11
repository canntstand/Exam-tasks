def f(x):
    P = 20 <= x <= 85
    Q = 30 <= x <= 65
    A = a1 <= x <= a2

    return (P == Q) <= (not A)


ox = [dx for x in range(1, 101) for dx in (x - 0.001, x, x + 0.001)]

m = []
for a1 in range(1, 101):
    for a2 in range(1, 101):
        if a1 < a2 and all(f(x) for x in ox):
            m.append(a2 - a1)

print(len(m))
