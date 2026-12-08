# ioc_tracker.py
# Track indicators of compromise (IOCs) in a login log.
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Search from log and keep only failed ones and return them as list."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed


def count_by_ip(events):
    """Count how many events each IP has Return a dictionary: IP -> number."""
    counts = {}
    for time, status, user, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    """Collect the user names from events return a set so each name is only there one time."""
    users = set()
    for time, status, user, ip in events:
        users.add(user)
    return users


def group_by_user(events):
    """Make a list of ips for each user and return a dictionary."""
    groups = {}
    for time, status, user, ip in events:
        if user not in groups:
            groups[user] = []
        groups[user].append(ip)
    return groups


def top_ip(counts):
    """Search for the ip with largest count and return a tuple that is sorted so the first one wins a tie."""
    top, most = None, 0
    for ip in sorted(counts):
        if counts[ip] > most:
            top, most = ip, counts[ip]
    return top, most


def show_menu():
    """Prints the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


def show_summary():
    """Prints the event,failed, unique ips and users with failures."""
    failed = failed_events()
    print("Events:", len(LOG))
    print("Failed:", len(failed))
    print("Unique IPs:", len(count_by_ip(LOG)))
    print("Users with failures:", ", ".join(sorted(users_of(failed))))


def show_counts():
    """Print the failed of each ip and add alert if the count at alert_limit or more and print top ip."""
    counts = count_by_ip(failed_events())
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    top, most = top_ip(counts)
    print(f"Top: {top} ({most})")


def show_user(user):
    """Prints how many fails one user has and their ips if there is no prints no failures."""
    groups = group_by_user(failed_events())
    if user not in groups:
        print(f"No failures for {user}.")
    else:
        ips = sorted(set(groups[user]))
        print(f"{user}: {len(groups[user])} failures from {', '.join(ips)}")


def show_blocked():
    """Print ips that in log and in blocklist."""
    seen = set(count_by_ip(LOG)) & BLOCKLIST
    print("Block-listed IPs seen:", ", ".join(sorted(seen)))


def watch(ip):
    """Add the ip to watchlist or print already watched and print the watchlist."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        counts = count_by_ip(LOG)
        print(f"Watching {ip}: {counts.get(ip, 0)} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


show_menu()
choice = input("Choice: ").strip().lower()
while choice != "q":
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ").strip().lower()
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    else:
        print("Unknown choice.")
    choice = input("Choice: ").strip().lower()
print("Bye.")
