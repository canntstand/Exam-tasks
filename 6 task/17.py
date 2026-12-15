from turtle import *

k = 2
tracer = 0

for _ in range(2):
    fd(150 * k)
    rt(120)
    
rt(300)

for _ in range(2):
    fd(75 * k)
    rt(120)
    fd(75 * k)
    lt(120)

rt(180)

for _ in range(2):
    fd(150 * k)
    rt(120)

lt(60)
fd(75 * k)

done()
