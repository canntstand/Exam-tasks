from itertools import *

s = "0123456"
cnt = 0

for i in product(s, repeat=6):
    i = "".join(i)

    if i.count("6") == 1 and i[0] != "0":
        i = i.replace("2", "0").replace("3", "1").replace("4", "0").replace("5", "1").replace("6", "0")

        if "00" not in i and "11" not in i:
            cnt += 1

print(cnt)
