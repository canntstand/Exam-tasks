from itertools import *

s = "012345678"
cnt = 0

for i in product(s, repeat=7):
    i = "".join(i)
    
    if i[0] not in "037" and all((n * 2) not in i for n in s):
        cnt += 1

print(cnt)