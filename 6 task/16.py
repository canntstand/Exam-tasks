from turtle import *

tracer(0)
screensize(2000, 2000)
k = 20
lt(90)

pendown()

for _ in range(9):
    fd(20 * k)
    rt(120)
    
penup()
    
for x in range(-40, 40):
    for y in range(-40, 40):
        goto(x * k, y * k)
        dot(4, "red")

done()