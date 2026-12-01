def f(s, e):
    if s == e: return True
    if s > e: return False
    
    return f(s + 1, e) + f(s + bin(s).count("1"), e)

print(f(5, 40))