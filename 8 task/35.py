from itertools import *

s = "БЕЛКА"
cnt = 0

for i in product(s, repeat=4):
    if i.count("Б") == 1:
        cnt += 1

print(cnt)