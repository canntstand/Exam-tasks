def f(n):
    nb = bin(n)[2:]
    if n % 2 == 0:
        nb = "10" + nb
    else:
        nb = "1" + nb + "01"

    return int(nb, 2)


ans = []
for n in range(19, 100):
    r = f(n)
    ans.append(r)
print(min(ans))
