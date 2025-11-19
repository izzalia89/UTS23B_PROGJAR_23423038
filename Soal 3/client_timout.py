import socket

HOST = "127.0.0.1"
PORT = 5050

try:
    # Timeout 3 detik hanya untuk proses connect
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)

    print("[CLIENT] Mencoba koneksi...")
    sock.connect((HOST, PORT))
    print("[CLIENT] Terhubung ke server!")

    # Setelah terhubung, set timeout 2 detik untuk proses menerima data
    sock.settimeout(2)

    # Kirim pesan
    sock.sendall(b"Halo Server (test timeout)")

    try:
        data = sock.recv(1024)
        print("[CLIENT] Balasan:", data.decode())

    except socket.timeout:
        print("Koneksi timeout!")   # Timeout saat membaca data

except socket.timeout:
    print("Koneksi timeout!")       # Timeout saat connect

except Exception as e:
    print("Error:", e)

finally:
    sock.close()
