#!/usr/bin/env python3
import ssl, socket, time

# Configuration
HOST = '127.0.0.1'
PORT = 8444
DATA_SIZE = 1024 * 32  # 32 KB
RECORD_SIZES = [256, 4096]  # small vs large TLS records

def run_server(record_size: int):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
    context.minimum_version = ssl.TLSVersion.TLSv1_3  

    sock = socket.socket()
    sock.bind((HOST, PORT))
    sock.listen(5)
    print("TLS server running on port 8444")

    conn, addr = sock.accept()
    print(f"Client connected: {addr}")
    sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    with context.wrap_socket(conn, server_side=True) as ssock:
            data = b"x" * DATA_SIZE
            start = time.time()
            for i in range(0, len(data), record_size):
                ssock.sendall(data[i:i+record_size])
                # ssock.flush() 
            end = time.time()
            print(f"[*] Sent {DATA_SIZE} bytes in {DATA_SIZE//record_size} records")
            print(f"[*] Time elapsed: {end - start:.4f} sec")

    sock.close()

if __name__ == "__main__":
    rs_input = input("Input record size 0: for small, 1: for large: ")
    try:
        rs = int(rs_input)
        if rs not in [0, 1]:
            raise ValueError
    except ValueError:
        print("Invalid input, defaulting to small record size (0).")
        rs = 0

    run_server(RECORD_SIZES[rs])
#for small record
    #overhead per record: 0.85 %
#for large rec
    # overhead per record: 0.05%
