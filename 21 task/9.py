def f(k1, k2, x, n):
    if k1 + k2 >= 211:
        return x % 2 == 0

    if x == n:
        return False

    if x % 2 == 0:
        return (
            f(k1 + 1, k2, x + 1, n)
            and f(k1 * 2, k2, x + 1, n)
            and f(k1, k2 + 1, x + 1, n)
            and f(k1, k2 * 2, x + 1, n)
        )

    return (
        f(k1 + 1, k2, x + 1, n)
        or f(k1 * 2, k2, x + 1, n)
        or f(k1, k2 + 1, x + 1, n)
        or f(k1, k2 * 2, x + 1, n)
    )


for s in range(1, 194):
    if f(17, s, 0, 4) and not f(17, s, 0, 2):
        print(s)