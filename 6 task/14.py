from turtle import *

tracer(0)
screensize(2000, 2000)
k = 20
lt(90)

for _ in range(7):
    fd(12 * k)
    rt(90)
    fd(20 * k)
    rt(90)

penup()

fd(1 * k)
rt(90)
fd(10 * k)
lt(90)

pendown()

for _ in range(7):
    fd(66 * k)
    rt(90)
    fd(92 * k)
    rt(90)

penup()

for x in range(-40, 40):
    for y in range(-40, 40):
        goto(x * k, y * k)
        dot(4)
        
exitonclick()