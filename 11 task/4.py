from math import *

for l in range(1000, 1, -1):
    i = ceil(log2(476 + 26 + 10))
    id = ceil(i * l / 8)

    if id * 5000 <= 1 * 1024 * 1024:
        print(l)
        break