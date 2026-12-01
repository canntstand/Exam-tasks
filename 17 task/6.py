l = [int(i) for i in open("17 task/17.txt")]
k = len([i for i in l if i % 100 == 0])

ans = []

for x, y in zip(l, l[1:]):
    if (x < 0 or y < 0) and x + y < k:
        ans.append(x + y)
        
print(len(ans), max(ans))