cnt = 0

for i in open("9 task/9.csv"):
    i = sorted(list(map(int, i.split(";"))))
    more = (i[-1] + i[0]) ** 2
    less = i[1] ** 2 + i[2] ** 2 + i[3] ** 2

    if more > less:
        cnt += 1

print(cnt)
