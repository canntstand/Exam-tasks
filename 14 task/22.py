from string import *

def int(s, n):
    s = s[::-1]
    sm = 0
    for i in range(len(s)):
        sm += printable.find(s[i]) * n ** i
    
    return sm

max_x = None

for x in range(0, 37):
    n1 = int(f"c59{printable[x]}ba98f", 37)
    n2 = int(f"e3{printable[x]}5da9c6", 37)
    
    if (n1 * n2) % 36 == 0:
        max_x = x

print(int(f"2{printable[max_x]}1", 37))
    