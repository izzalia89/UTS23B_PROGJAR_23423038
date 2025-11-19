import socket

HOST = "0.0.0.0"   # Listen ke semua interface
PORT = 5050

# Membuat socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"[SERVER] Menunggu koneksi di port {PORT}...")

conn, addr = server_socket.accept()
print(f"[SERVER] Terhubung dengan {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break

    pesan = data.decode()
    print(f"[SERVER] Menerima: {pesan}")

    # Kirim kembali ke client (echo)
    conn.sendall(data)

conn.close()
server_socket.close()
