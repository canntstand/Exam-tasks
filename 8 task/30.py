from itertools import *

s = sorted("АЛГОРИТМ")

for n, i in enumerate(product(s, repeat=5)):
    i = "".join(i)
    n += 1
    
    if n % 2 == 0 and i[0] not in "АГ" and i.count("Р") >= 2:
        print(i)
        break