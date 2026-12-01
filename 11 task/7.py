from math import *

i = ceil(log2(10 + 62))

for l in range(1, 1000):
    sn = ceil(i * l / 8)
    
    if sn * 5_895_222 > 23 * 1024 * 1024:
        print(l)
        break