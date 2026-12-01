from string import printable

for x in printable[:19]:
    n = int(f"76{x}79645", 19) + int(f"35{x}42", 19) + int(f"332{x}6", 19)
    
    if n % 18 == 0:
        print(n // 18)