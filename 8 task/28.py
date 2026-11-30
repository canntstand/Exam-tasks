from itertools import *

s = "01234567"
cnt = 0

for i in product(s, repeat=5):
    i = "".join(i)

    if i[0] != "0" and i.count("6") == 1:
        index = i.index("6")

        if (
            (index == 0 and int(i[index + 1]) % 2 == 0)
            or (
                index > 0
                and index < 4
                and int(i[index + 1]) % 2 == 0
                and int(i[index - 1]) % 2 == 0
            )
            or (index == 4 and int(i[index - 1]) % 2 == 0)
        ):
            cnt += 1


print(cnt)