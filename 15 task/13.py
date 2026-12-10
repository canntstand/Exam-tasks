B = range(290, 751)
C = range(135, 676)
A = []

for x2 in range(1, 2000):
    x = x2 / 2
    in_B = 290 <= x <= 750
    in_C = 135 <= x <= 675
    in_A = x in A

    eq1 = (not in_B) and in_C
    eq2 = (not in_A) and in_C
    eq3 = eq2 <= in_B
    eqf = eq1 <= eq3

    if not eqf:
        A.append(x)

print(max(A) - min(A))
