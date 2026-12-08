l = [int(i) for i in open("17 task/17.txt")]
ans = []

mv = min([i for i in l if i % 33 == 0 and i > 0])

for pair in zip(l, l[1:]):
    n1 = pair[0]
    n2 = pair[1]

    if n1 != n2 and abs(n1 - n2) % mv == 0:
        ans.append(n1 + n2)

print(len(ans), max(ans))
