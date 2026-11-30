def to_4(n):
    n4 = ""

    while n > 0:
        n4 += str(n % 4)
        n //= 4

    return n4[::-1]


max = 0

for x in range(1, 3001):
    n = 4**210 + 4**110 - x
    n4 = to_4(n)
    count = n4.count("0")

    if count > max:
        max = count
        min_x = x

print(min_x)
