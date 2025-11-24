from scapy.all import sniff

def process_packet(packet):
    print(packet.summary())

def main():
    print("Starting packet capture... (Ctrl + C to stop)")
    
    sniff(
        prn=process_packet,      # function to run on each packet
        store=False              # do not store packets in memory
    )

if _name_ == "_main_":
    main()