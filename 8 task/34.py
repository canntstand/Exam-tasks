from itertools import *
cnt = 0

for i in product("0123456", repeat=5):
    s = "".join(i)
    if s[0] != "0" and s.count("0") == 1 and s.count("1") <= 2:
        cnt += 1

print(cnt)