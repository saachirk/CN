
# Leaky Bucket Algorithm

bucket_size = int(input("Enter bucket size: "))
n = int(input("Enter number of packets: "))

packets = []

for i in range(n):
    p = int(input(f"Enter packet {i+1} size: "))
    packets.append(p)

out_rate = int(input("Enter output rate: "))

remaining = 0

print("\n{:<5} {:<10} {:<25} {:<10} {:<10}".format(
    "i", "a[i]", "Accepted by bucket", "Sent", "Remaining"
))
print("-" * 65)

for i in range(n):
    incoming = packets[i]

    available = bucket_size - remaining

    if incoming > available:
        accepted = "Dropped"
        sent = 0
        remaining = 0

    else:
        accepted = incoming
        remaining += incoming

        sent = min(remaining, out_rate)
        remaining -= sent

    print("{:<5} {:<10} {:<25} {:<10} {:<10}".format(
        i + 1, incoming, accepted, sent, remaining
    ))

# Send remaining packets
while remaining > 0:
    sent = min(remaining, out_rate)
    remaining -= sent

    print("{:<5} {:<10} {:<25} {:<10} {:<10}".format(
        "-", 0, 0, sent, remaining
    ))
