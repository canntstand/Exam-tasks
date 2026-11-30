from math import *

for x in range(1, 1000):
    i = ceil(log2(x))
    sn = ceil(261 * i / 8)
    if sn * 252_500 > 31 * 1024 * 1024:
        print(x)
        break
