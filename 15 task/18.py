def f(x, y):
    return not ((3 * x + 2 * y > 25) or (x > 2 * y) or (x + 4 * y < A))


for A in range(1, 1000):
    if any(f(x, y) for x in range(0, 1000) for y in range(0, 1000)):
        print(A)
