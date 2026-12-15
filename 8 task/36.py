from itertools import *
from string import printable

cnt = 0

for i in product(printable[:16], repeat=4):
    if (
        i.count("3") == 1
        and i[0] != "0"
        and i[0] != i[1] != i[2] != i[3]
    ):
        cnt += 1

print(cnt)