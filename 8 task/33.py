from itertools import *

s = sorted("СИМВОЛ")
n = 0

for i in product(s, repeat=5):
    i = "".join(i)
    n += 1
    if n % 2 != 0 and i[0] not in "ОС" and i.count("В") == 1 and i.count("С") <= 1:
        print(n)
