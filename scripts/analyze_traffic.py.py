import csv
import os
from collections import Counter

csv_file = os.path.join('analysis', 'traffic_summary.csv')

if not os.path.exists(csv_file):
    print("CSV file not found")
    exit(1)

protocol_counter = Counter()
total_packets = 0
total_length = 0

print("Starting traffic analysis...", flush=True)

with open(csv_file, 'r', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)

    for row in reader:
        try:
            protocol = row['protocol']
            length = int(row['length'])
        except:
            continue

        protocol_counter[protocol] += 1
        total_packets += 1
        total_length += length

        if total_packets % 500 == 0:
            print(f"Processed packets: {total_packets}", flush=True)

if total_packets == 0:
    print("No valid packets found")
    exit(1)

average_size = total_length / total_packets

print("\n=== Network Traffic Analysis ===", flush=True)
print(f"Total Packets: {total_packets}", flush=True)
print(f"Average Packet Size: {average_size:.2f} bytes\n", flush=True)

print("Protocol Distribution (Top 10):", flush=True)
for proto, count in protocol_counter.most_common(10):
    percentage = (count / total_packets) * 100
    print(f"{proto}: {count} packets ({percentage:.2f}%)", flush=True)