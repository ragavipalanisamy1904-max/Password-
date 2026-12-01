import socket

port = int(input("Enter port number: "))

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.settimeout(2)

result = sock.connect_ex(("127.0.0.1", port))

if result == 0:
    print("Port is OPEN")
else:
    print("Port is CLOSED")

sock.close()
