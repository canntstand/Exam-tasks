from math import *

for x in range(1, 10000):
    i = ceil(log2(x))
    sn = ceil(i * 119 / 8)

    if 125_300 * sn > 23 * 1024 * 1024:
        print(x)
        break
