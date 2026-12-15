from string import printable

def to_8(n):
    n8 = ""
    while n > 0:
        n8 += printable[n % 8]
        n //= 8
    return n8[::-1]

def f(n):
    n8 = to_8(n)
    
    if n % 2 != 0:
        n8 += "00"
    else:
        n8 += "10"
    
    return int(n8, 8)

ans = []

for n in range(1, 10**6):
    r = f(n)
    
    if len(str(r)) == 3:
        ans.append(r)
        
print(len(ans))
    