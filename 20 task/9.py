def f(k1, k2, x):
    if k1 + k2 >= 211 and x == 3:
        return True
    if k1 + k2 < 211 and x == 3:
        return False
    if k1 + k2 >= 211 and x != 3:
        return False

    if x % 2 != 0:
        return (
            f(k1 + 1, k2, x + 1)
            and f(k1 * 2, k2, x + 1)
            and f(k1, k2 + 1, x + 1)
            and f(k1, k2 * 2, x + 1)
        )
    return (
        f(k1 + 1, k2, x + 1)
        or f(k1 * 2, k2, x + 1)
        or f(k1, k2 + 1, x + 1)
        or f(k1, k2 * 2, x + 1)
    )


for s in range(1, 194):
    if f(17, s, 0):
        print(s)
