# ip_counter.py

def count_ips(ips):
    """returns a dictionary which contains how many times it appeared"""
    counts = {}
    for ip in ips:
        if ip not in counts:
            counts[ip] = 1
        else:
            counts[ip] += 1
    return counts


def most_frequent(counts):
    """returns a tuple that contains the ip and count and the top and most valuse of them which change if another is found"""
    top, most = None, 0
    for ip in sorted(counts):
        if counts[ip] > most:
            top, most = ip, counts[ip]
    return top, most


ips = input("IP addresses: ").split()

if len(ips) == 0:
    print("No addresses.")
else:
    counts = count_ips(ips)
    print("Total:", int(len(ips)))
    print("Unique:", int(len(counts)))
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    top, most = most_frequent(counts)
    print(f"Most frequent: {top} ({most})")