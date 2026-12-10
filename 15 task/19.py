def tri(x, y, z):
    return x + y > z and x + z > y and y + z > x
    
def f(x):
    return not ((tri(x, 11, 18) == (not (max(x, 5) > 68))) and tri(x, A, 5))

for A in range(1, 1000):
    if all(f(x) for x in range(10 ** 6)):
        print(A)