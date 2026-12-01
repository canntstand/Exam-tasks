def f(n):
    nb = bin(n)[2:]
    if n % 2 == 0:
        nb = "11" + nb + "11"
    else:
        nb = "1" + nb + "00"
        
    return int(nb, 2)

for n in range(1, 1000):
    r = f(n)
    
    if r <= 113:
        print(r)