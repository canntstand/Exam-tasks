from string import printable
def to_32(n):
    n32 = ""
    while n > 0:
        n32 += printable[n % 32]
        n //= 32
    return n32[::-1]

n = 2 ** 2048 + 32 ** 102 - 8 * 4 ** 128
n32 = to_32(n)

cnt = 0

for x in n32:
    if x not in "0123456789":
        cnt += 1

print(cnt)