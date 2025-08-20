import socket
import time

server_name = "localhost"
server_port = 12000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(1.0)

for n in range(1, 11):
    try:
        time_to_send = time.time()
        message = f"PING {n} {time_to_send}"

        client_socket.sendto(message.encode(), (server_name, server_port))

        message, address = client_socket.recvfrom(1024)
        
        time_to_recv = time.time()
        rtt = time_to_recv - time_to_send
        
        print(f"RTT {rtt:.4f}s - { message.decode()}")
    except socket.timeout:
        print("Timeout")
