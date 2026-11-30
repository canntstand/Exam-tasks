from math import *

for x in range(1, 1000):
    i = ceil(log2(26 * 2 + 10 + x))
    id = ceil(30 * i / 8)
    
    if id * 5200 <= 150 * 1024:
        print(x)