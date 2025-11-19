import socket
import threading

HOST = "0.0.0.0"
PORT = 5050

clients = []  # Menyimpan semua koneksi client

def broadcast(pesan, sender_conn):
    for client in clients:
        if client != sender_conn:  # Jangan kirim ke pengirim
            try:
                client.sendall(pesan)
            except:
                client.close()
                clients.remove(client)

def handle_client(conn, addr):
    print(f"[SERVER] Client terhubung: {addr}")
    clients.append(conn)

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break

            pesan = data.decode()
            print(f"[SERVER] Pesan dari {addr}: {pesan}")

            # Broadcast ke client lain
            broadcast(f"[{addr}] {pesan}".encode(), conn)

        except:
            break

    conn.close()
    clients.remove(conn)
    print(f"[SERVER] Client putus: {addr}")

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER] Menunggu koneksi di port {PORT}...")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()
