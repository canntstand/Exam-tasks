l = [list(map(int, i.split())) for i in open("9 task/9.txt")]
n = 1


for i in l:
    i3 = [x for x in i if i.count(x) == 3]
    i1 = [x for x in i if i.count(x) == 1]

    if len(i1) == 4 and len(i3) == 3 and sum(i1) / len(i1) > i3[0]:
        print(n)
    n += 1
