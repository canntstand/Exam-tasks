from itertools import *

def f(x,y,w,z):
    return x and (y<=z) or w

s = set()

for a1,a2,a3,a4,a5,a6 in product([0,1],repeat=6):
    t = [(1,0,a1,1),(a2,0,1,a3),(a4,0,a5,a6)]
    if len(set(t))==3:
        for p in permutations('xywz'):
            if [f(**dict(zip(p,r))) for r in t]==[0,0,0]:
                s.add(p)

print(len(s))