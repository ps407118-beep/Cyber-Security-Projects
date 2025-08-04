# Callback function to process and display each packet
def packet_callback(packet):
    print("="*60)
    if IP in packet:
        print(f"Source IP: {packet[IP].src}")
        print(f"Destination IP: {packet[IP].dst}")
        print(f"Protocol: {packet[IP].proto}")
        if TCP in packet:
            print("Transport Layer: TCP")
            print(f"Source Port: {packet[TCP].sport}, Destination Port: {packet[TCP].dport}")
        elif UDP in packet:
            print("Transport Layer: UDP")
            print(f"Source Port: {packet[UDP].sport}, Destination Port: {packet[UDP].dport}")
        else:
            print("Transport Layer: Other")
    else:
        print("Non-IP Packet")

    # Show payload if present
    if Raw in packet:
        # Show only the first 100 bytes for readability
        print(f"Payload (first 100 bytes): {repr(packet[Raw].load[:100])}")

# Start sniffing (may require admin/root privileges)
print("Starting packet capture. Press CTRL+C to stop.")
sniff(prn=packet_callback, count=10, filter="ip")
