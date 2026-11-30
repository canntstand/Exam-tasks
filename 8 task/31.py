from itertools import *

s = "ЧОАНИМЕ"
cnt = 0

for i in product(s, repeat=4):
    i = "".join(i)
    
    if i.count("М") == 3:
        cnt += 1

for i in product(s, repeat=5):
    i = "".join(i)
    
    if i.count("М") == 3:
        cnt += 1

for i in product(s, repeat=6):
    i = "".join(i)
    
    if i.count("М") == 3:
        cnt += 1

print(cnt)