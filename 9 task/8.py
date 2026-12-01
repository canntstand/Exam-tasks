f = open("9 task/8.txt")
cnt = 0

for i in f:
    i = list(map(int, i.split()))
    cnt1 = 0
    summ_repeat = 0
    summ_donot_repeat = 0
    
    for j in set(i):
        jcounter = i.count(j)
        if jcounter > 1:
            if jcounter == 2:
                cnt1 += 1
            summ_repeat += j * jcounter
        else:
            summ_donot_repeat += j
            
    if cnt1 == 2 and summ_repeat > summ_donot_repeat:
        cnt += 1

print(cnt)
    