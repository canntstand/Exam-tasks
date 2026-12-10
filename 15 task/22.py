def f(x):
    Q = 12 <= x <= 76
    P = 5 <= x <= 47
    R = 58 <= x <= 98
    A = a1 <= x <= a2
    return Q <= ((not P) <= (((not R) and (not A)) <= (not Q)))

ox = []
for x in (5, 12, 47, 58, 76, 98):
    ox.extend([x - 0.01, x, x + 0.01])
    
m = []
for a1 in ox:
    for a2 in ox:
        if a1 < a2 and all(f(x) for x in ox):
            m.append(a2 - a1)

print(min(m))