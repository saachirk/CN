
# Congestion Control using Leaky Bucket Algorithm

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

    accepted = min(incoming, available)
    dropped = incoming - accepted

    remaining += accepted

    sent = min(remaining, out_rate)
    remaining -= sent

    if dropped > 0:
        status = f"{accepted} (Dropped: {dropped})"
    else:
        status = str(accepted)

    print("{:<5} {:<10} {:<25} {:<10} {:<10}".format(
        i + 1, incoming, status, sent, remaining
    ))

# Empty the bucket
while remaining > 0:
    sent = min(remaining, out_rate)
    remaining -= sent

    print("{:<5} {:<10} {:<25} {:<10} {:<10}".format(
        "-", 0, 0, sent, remaining
    ))
