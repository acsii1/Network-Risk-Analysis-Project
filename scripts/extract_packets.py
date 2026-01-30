from scapy.all import rdpcap
import csv
import os

pcap_file = os.path.join('data', 'suspicious.pcapng')
output_file = os.path.join('analysis', 'traffic_summary.csv')

if not os.path.exists(pcap_file):
    print(f"PCAP file not found: {pcap_file}")
    exit(1)

packets = rdpcap(pcap_file)

os.makedirs(os.path.dirname(output_file), exist_ok=True)

with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['protocol', 'length'])

    for pkt in packets:
        try:
            protocol = pkt.lastlayer().name
        except:
            protocol = "UNKNOWN"
        length = len(pkt)
        writer.writerow([protocol, length])

print(f"Done. File created: {output_file}")