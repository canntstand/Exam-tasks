from itertools import permutations, product


def f(x, y, z, w):
    return (x or y) and not (y == z) and not w


for a, a2, a3, a4 in product([0, 1], repeat=4):
    table = [(1, a, 1, a2), (0, 1, a3, 0), (a4, 1, 1, 0)]

    if len(set(table)) == 3:
        for p in permutations("xyzw"):
            if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
                print(p)
