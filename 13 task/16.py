from ipaddress import *

net = ip_network("101.157.240.0/255.255.252.0", 0)
cnt = 0

for ip in net:
    ip = list(map(lambda x: bin(int(x))[2:], str(ip).split(".")))
    if ip[0].count("1") + ip[1].count("1") > ip[2].count("1") + ip[3].count("1"):
        cnt += 1
        
print(cnt)
    