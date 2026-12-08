f = {}

for n in range(1, 19):
    f[n] = 5

for n in range(19, 157164):
    if n > 30: del f[n - 30]
    f[n] = (n + 4) * f[n - 7]

print((f[157163] // 234 + f[157149] // 533) // f[157142])