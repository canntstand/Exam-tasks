def f(x, y):
    return (y * x < A)

a = []
max_a = 0

for x in range(0, 681):
    for y in range(1, 681):
        if x <= 680 and x >= 5 * y:
            a.append((x, y))
            
for x, y in a:
    i = x * y
    
    if i > max_a:
        max_a = i

print(max_a + 1)