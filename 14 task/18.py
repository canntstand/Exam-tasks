n = 7 * 5 ** 123 + 6 * 5 ** 111 - 5 * 25 ** 50 + 4 * 125 ** 30 - 3 * 5 ** 10

def to_5(n):
    k = 0
    while n > 0:
        if n % 5 == 4:
            k += 1
        n //= 5
    
    return k

print(to_5(n))