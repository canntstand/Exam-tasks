def f(x):
    P = x in {2, 4, 6, 8, 10, 12, 14, 16, 18, 20}
    Q = x in {5, 10, 15, 20, 25, 30, 35, 40, 45, 50}
    A = x in a

    return (A <= P) or ((not Q) <= (not A))


a = set(range(1, 1000))
for x in range(1, 1000000):
    if not f(x):
        a.remove(x)

print(a)
