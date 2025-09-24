import socket
try:
    s = socket.socket()
    s.connect(('localhost', 12345))
    print(s.recv(1024).decode())
    s.close()
except Exception as e:
    print("Connection error:", e)