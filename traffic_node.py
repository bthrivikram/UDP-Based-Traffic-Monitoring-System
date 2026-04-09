import socket
import time
import random
import sys

SERVER_IP = "127.0.0.1"
SERVER_PORT = 5000

if len(sys.argv) < 2:
    print("Usage: python traffic_node.py NODE_ID")
    exit()

NODE_ID = sys.argv[1]

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print(f"🚥 Traffic Node {NODE_ID} Started...\n")

signals = ["RED", "GREEN", "YELLOW"]

while True:
    vehicle_count = random.randint(0, 60)
    signal_status = random.choice(signals)
    timestamp = time.time()

    message = f"{NODE_ID}|{timestamp}|{vehicle_count}|{signal_status}"

    sock.sendto(message.encode(), (SERVER_IP, SERVER_PORT))

    print(f"Sent: {message}")

    time.sleep(5)  # send every 5 seconds