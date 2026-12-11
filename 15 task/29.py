from itertools import product

a = set()

def f(x):
    P = x[0]+x[1] == "11"
    Q = x[-1] == "0"
    A = x in a
    return (not A) <= (not P or Q)

for x in product('01', repeat=8):
    if not f(x):
        a.add(x)

print(len(a))