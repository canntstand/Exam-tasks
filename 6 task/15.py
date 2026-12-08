from turtle import *

tracer(0)
screensize(2000, 2000)
lt(90)
k = 20

for _ in range(2):
    fd(3 * k)
    lt(90)
    bk(10 * k)
    lt(90)

penup()

bk(10 * k)
rt(90)
fd(8 * k)
lt(90)

pendown()

for _ in range(2):
    fd(16 * k)
    rt(90)
    fd(8 * k)
    rt(90)

penup()

for x in range(-40, 40):
    for y in range(-40, 40):
        goto(x * k, y * k)
        dot(4, "red")

done()

print(30 - 6 + 8 * 16)