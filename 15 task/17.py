def f(x):
    return ((x & 84653 != 0) or (x & 51763 != 0)) <= (x & A > 0)


for A in range(1, 1_000_000):
    if all(f(x) for x in range(0, 10**6)):
        print(A)
        break
