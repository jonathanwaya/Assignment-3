import socket
s = socket.socket()
s.bind(('localhost', 12345))
s.listen(1)
conn, addr = s.accept()
conn.send(b"Hello from server!")
conn.close()


