print("x y z w F")

for x in range(0, 2):
    for y in range(0, 2):
        for z in range(0, 2):
            for w in range(0, 2):
                eq = int(((w == (not x)) <= (not (z <= w))) or not y)

                if eq == 0:
                    print(x, y, z, w, eq)
