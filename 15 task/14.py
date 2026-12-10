P = {2, 4, 6, 8, 10, 12, 14, 16, 18, 20}
Q = {3, 6, 9, 12, 15, 18, 21, 24, 27, 30}
A = set()

for x in range(1, 1000):
    if x in Q and x not in P:
        A.add(x)

print(len(A), A)
