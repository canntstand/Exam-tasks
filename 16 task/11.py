from sys import setrecursionlimit
from functools import lru_cache

setrecursionlimit(5000)

@lru_cache(None)
def f(n):
    if n == 1:
        return 1
    if n > 1:
        return (n - 1) * f(n - 1)

print(3 * f(32028) - f(32027) / f(32026))