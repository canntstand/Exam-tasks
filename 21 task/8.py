def f(x, k1, k2):
    if (k1 + k2 >= 120 or k1 * k2 >= 1000) and (x == 3 or x == 5):
        return True
    if (k1 + k2 < 120 and k1 * k2 < 1000) and x == 5:
        return False
    if (k1 + k2 >= 120 or k1 * k2 >= 1000) and x < 5:
        return False

    if x % 2 != 0:
        return (
            f(x + 1, k1 + 2, k2)
            and f(x + 1, k1 * 2, k2)
            and f(x + 1, k1, k2 + 2)
            and f(x + 1, k1, k2 * 2)
        )

    return (
        f(x + 1, k1 + 2, k2)
        or f(x + 1, k1 * 2, k2)
        or f(x + 1, k1, k2 + 2)
        or f(x + 1, k1, k2 * 2)
    )


for s in range(1, 46):
    if f(1, 22, s):
        print(s)