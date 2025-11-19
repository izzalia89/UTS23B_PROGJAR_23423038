import socket

HOST = "127.0.0.1"   # Server lokal, ubah jika berbeda jaringan
PORT = 5050

# Membuat socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

pesan = "Tes Koneksi"
client_socket.sendall(pesan.encode())

# Menerima balikan dari server
data = client_socket.recv(1024)

print(f"[CLIENT] Server membalas: {data.decode()}")

client_socket.close()
