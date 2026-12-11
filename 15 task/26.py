def f(x):
    P = {1, 2, 3, 4}
    Q = {1, 2, 3, 4, 5, 6}
    
    return (not (x in A)) <= ((not (x in P)) or (not (x in Q)))

A = set()

for x in range(1, 1000):
    if not f(x):
        A.add(x)

print(len(A))