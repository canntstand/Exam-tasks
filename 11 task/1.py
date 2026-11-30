from math import *

n = 10 + 26 + 26 + 70

i = ceil(log2(n))

n2 = ceil(18 * i / 8)

detal = 100 * 1024 // 2000

print(detal - n2)
