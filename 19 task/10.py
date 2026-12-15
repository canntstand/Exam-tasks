def f(s, c, end):
    if s <= 87 or c > end: return c % 2 == end % 2
    h = [f(s - 2, c + 1, end), f(s // 2, c + 1, end)]
    
    return any(h) if (c + 1) % 2 == end % 2 else all(h)

print(19, [s for s in range(88, 1000) if f(s, 0, 2)])
print(20, [s for s in range(88, 1000) if f(s, 0, 3) and not f(s, 0, 1)])
print(21, [s for s in range(88, 1000) if f(s, 0, 4) and not f(s, 0, 2)])