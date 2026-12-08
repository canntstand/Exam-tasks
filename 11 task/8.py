from math import log2, ceil

for n in range(1, 10000):
    i = ceil(log2(n))
    sn = ceil(105 * i / 8)

    if sn * 65536 >= 7 * 1024 * 1024:
        print(n)
        break
