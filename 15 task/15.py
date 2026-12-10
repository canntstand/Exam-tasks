def d(n, m):
    return n % m == 0


def f(x):
    return (not d(x, A)) <= (d(x, 6) <= (not d(x, 4)))


for A in range(1, 1000):
    if all(f(x) for x in range(1, 1000)):
        print(A)
