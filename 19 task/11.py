def f(s1, s2, c, end):
    if s1 + s2 >= 227 or c > end:
        return c % 2 == end % 2
    
    h = [f(s1 + 1, s2, c + 1, end), f(s1 * 2, s2, c + 1, end), f(s1, s2 + 1, c + 1, end), f(s1, s2 * 2, c + 1, end)]
    
    return any(h) if (c + 1) % 2 == end % 2 else all(h)

def f19(s1, s2, c, end):
    if s1 + s2 >= 227 or c > end:
        return c % 2 == end % 2
    
    h = [f(s1 + 1, s2, c + 1, end), f(s1 * 2, s2, c + 1, end), f(s1, s2 + 1, c + 1, end), f(s1, s2 * 2, c + 1, end)]
    
    return any(h)

print(19, min([s for s in range(1, 210) if f19(17, s, 0, 2)]))
print(20, sorted([s for s in range(1, 210) if f(17, s, 0, 3) and not f(17, s, 0, 1)])[0:2])
print(21, min([s for s in range(1, 210) if f(17, s, 0, 4) and not f(17, s, 0, 2)]))