import socket
import time
import csv
import os

UDP_IP = "0.0.0.0"
UDP_PORT = 5000
HISTORY_FILE = "traffic_history.csv"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

print("🚦 Central Traffic Server Started on Port 5000...\n")

packet_count = 0
start_time = time.time()
CONGESTION_THRESHOLD = 40

# Create CSV file with header if it does not exist
if not os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Node",
            "Send_Time",
            "Receive_Time",
            "Vehicle_Count",
            "Signal",
            "Latency"
        ])

while True:
    data, addr = sock.recvfrom(1024)
    receive_time = time.time()
    packet_count += 1

    message = data.decode()

    try:
        node, timestamp, vehicle_count, signal = message.split("|")
        vehicle_count = int(vehicle_count)
        send_time = float(timestamp)
    except:
        print("Invalid packet format")
        continue

    latency = receive_time - send_time

    # Store history in file
    with open(HISTORY_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            node,
            send_time,
            receive_time,
            vehicle_count,
            signal,
            round(latency, 4)
        ])

    print(f"Node: {node}")
    print(f"Vehicles: {vehicle_count}")
    print(f"Signal: {signal}")
    print(f"Latency: {latency:.4f} sec")

    if vehicle_count > CONGESTION_THRESHOLD:
        print(f"⚠ ALERT: Congestion detected at {node}!")

    print("-" * 40)

    # Throughput every 10 seconds
    if time.time() - start_time >= 10:
        duration = time.time() - start_time
        throughput = packet_count / duration
        print(f"\n📊 Throughput: {throughput:.2f} packets/sec\n")
        packet_count = 0
        start_time = time.time()