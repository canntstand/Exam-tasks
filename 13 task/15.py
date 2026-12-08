def f(s, e):
    if s == e:
        return 1
    if s > e:
        return 0

    s_sum = sum([int(i) for i in str(s)])

    if s_sum < 10:
        return f(s + 1, e) + f(int(str(s) + str(s_sum)), e)
    else:
        return f(s + 1, e)


print(f(3, 200))
