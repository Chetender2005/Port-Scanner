import socket
from datetime import datetime
services = {
    135:"RPC",
    443:"HTTPS",
    445:"SMB",
    80:"HTTP",
    22:"SSH",
    902:"VM Ware",
    912:"VM Ware"
}
target = input("Please enter target IP:- ")
start_port = int(input("Please enter Start Port:- "))
end_port = int(input("Please enter End Port:- "))
start_time = datetime.now()
for port in range(start_port,end_port):
    sock = socket.socket()
    sock.settimeout(0.5)
    result = sock.connect_ex((target,port))
    sock.close()
    if result == 0:
        print("OPEN",port,"-->",services.get(port,"Unknown"))
end_time = datetime.now()
print("Time taken:- ",end_time - start_time)        
print("Scan Completed!") 