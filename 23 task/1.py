def f(s, e, c):
    if s == e: return 1
    if s > e: return 0
    if s == 27: return 0
    if c >= 15: return 0
    
    return f(s + 2, e, c + 1) + f(s * 3, e, c + 1) + f(s ** 3, e, c + 1)

print(f(3, 125, 0))