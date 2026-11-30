from string import printable

for p in range(7, 37):
    for x in printable[:p]:
        for y in printable[:p]:
            for z in printable[:p]:
                
                if int(f"{y}4{y}", p) + int(f"{y}65", p) == int(f"{x}{z}33", p):
                    print(int(f"{x}{y}{z}", p))
