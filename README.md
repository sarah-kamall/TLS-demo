# TLS Record Size Optimization Demo

In this demo, we try to show what is the optimal record size of TLS. We take into account the MTU and the network latency 

## Requirements

To run this demo, you need:

- Ubuntu 22+

- openssl (client and server)

- nginx or a simple Python TLS server (ssl module)

- Wireshark or tcpdump for packet capture

- Python 3 for scripting (optional for dynamic demo)
## Step 1: Setup a TLS Server

Option A: Quick Python TLS server
```sh
mkdir ./tls-demo && cd ./tls-demo
openssl req -x509 -newkey rsa:2048 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"
```

Create server.py:
```py
import ssl, socket

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
context.minimum_version = ssl.TLSVersion.TLSv1_2   # change to TLSv1_3 later

sock = socket.socket()
sock.bind(('0.0.0.0', 8443))
sock.listen(5)
with context.wrap_socket(sock, server_side=True) as ssock:
    print("TLS server running on port 8443")
    conn, addr = ssock.accept()
    with conn:
        print("Connection from", addr)
        data = conn.recv(1024)
        conn.sendall(b"Hello TLS client")

```
this creates a self signed certificate and a private key using RSA

Run:

```sh
python3 server.py
```

## Step 2: Connect with OpenSSL Client

Test TLS 1.2 first:
```sh
openssl s_cl
```
Then TLS 1.3:
```sh
openssl s_client -connect localhost:8443 -tls1_3
```

Explain: Highlight the handshake differences in output (ClientHello, ServerHello, key exchange). TLS 1.3 completes faster (1 RTT vs 2 RTT).

Also view overhead of packets headers on wireshark 