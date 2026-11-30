def to_7(n):
    n7 = ""

    while n > 0:
        n7 += str(n % 7)
        n //= 7

    return n7[::-1]


for x in range(0, 2301):
    n = 7**350 + 7**150 - x
    n7 = to_7(n)

    if n7.count("0") == 200:
        print(x)
