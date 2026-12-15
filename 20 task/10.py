def f(k, x, end):
    if k >= 132 or x > end:
        return x % 2 == end % 2

    h = [f(k + 3, x + 1, end), f(k + 6, x + 1, end), f(k * 3, x + 1, end)]

    return any(h) if (x + 1) % 2 == end % 2 else all(h)


print(20, [s for s in range(1, 131) if not f(s, 0, 1) and f(s, 0, 3)])
