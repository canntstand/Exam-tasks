from itertools import *

def f(x, y, z, w):
    return y and (z == (w <= (x or z)))

for a1, a2, a3, a4, a5 in product([0, 1], repeat=5):
    table = [(a1, 0, a2, 0), (a3, a4, 0, 1), (1, a5, 0, 1)]
    
    if len(set(table)) == 3:
        for p in permutations("xyzw"):
            if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
                print(p)