import socket
import threading

HOST = "127.0.0.1"
PORT = 5050

def terima_pesan(sock):
    while True:
        try:
            data = sock.recv(1024)
            if data:
                print(data.decode())
        except:
            break

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    # Thread menerima pesan
    threading.Thread(target=terima_pesan, args=(sock,), daemon=True).start()

    print("Ketik pesan, ENTER untuk kirim:")
    while True:
        msg = input()
        sock.sendall(msg.encode())

if __name__ == "__main__":
    main()
