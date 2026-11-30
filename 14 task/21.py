from string import printable

min_x = None

for x in range(0, 21):
    if all(
        (int(f"32{printable[y]}{printable[x]}A", 21) + int(f"16{printable[y]}18", 21))
        % 12
        == 0
        for y in range(1, 21, 2)
    ):
        min_x = x
        break

print((int(f"32{printable[7]}{printable[min_x]}A", 21) + int(f"16{printable[7]}18", 21)) // 12)
