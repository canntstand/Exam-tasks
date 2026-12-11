def f(x):
    B = {2, 4, 9, 10, 15}
    C = {3, 8, 9, 10, 20}
    
    return (not ((x in B) == (x in A))) <= ((x in C) == (x in A))

A = set()
for x in range(1, 1000):
    if not f(x):
        A.add(x)

print(A)