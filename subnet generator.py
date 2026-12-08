import ipaddress

def subnet_info(cidr):
    net = ipaddress.ip_network(cidr, strict=False)
    hosts = list(net.  hosts())
    print("Network:      ", net.network_address)
    print("Broadcast:    ", net.broadcast_address)
    print("Mask:         ", net.netmask)
    print("First Host:   ", hosts[0])
    print("Last Host:    ", hosts[-1])
    print("Usable Hosts: ", len(hosts))



while True:
    cidr = input("\nEnter IP/prefix (or q to quit): ")
    if cidr.lower() == "q":
        break
    try:
        subnet_info(cidr)
    except ValueError:
        print("That's not a valid address. Please try again.")

        
    





    
net = ipaddress.ip_network("192.168.1.10/24", strict=False)

print(net)
print(type(net))
print(net.prefixlen)
print(net.num_addresses)
print(type(net.network_address))