from math import *

i = ceil(log2(10 + 52 + 458))

for l in range(1, 1000):
    sn = ceil(l * i / 8)
    
    if sn * 862 <= 276 * 1024:
        print(l)