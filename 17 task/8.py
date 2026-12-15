l = [int(i) for i in open("17 task/17.txt")]
max25 = max([i for i in l if str(i)[-2:] == "25"])
ans = []

for x, y, z in zip(l, l[1:], l[2:]):
    cnt4n = sum([1 if len(str(abs(i))) == 4 else 0 for i in (x, y, z)])
    summ = x + y + z
    if cnt4n <= 2 and summ <= max25:
        ans.append(summ)

print(len(ans), max(ans))
