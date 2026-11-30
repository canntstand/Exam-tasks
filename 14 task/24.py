from string import printable

for p in range(6, 37):
    for q in range(6, 37):
        if int("24351", p) == int("14325", q):
            print(int("14325", q))
