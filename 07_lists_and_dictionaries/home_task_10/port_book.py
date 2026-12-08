# port_book.py

services = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def describe(port):
    """returns the service name or unknown"""
    return services.get(port, "unknown")


known = []
unknown = []

while True:
    text = input("Port (or done): ")
    if text == "done":
        break
    if not text.isdigit():
        print("Not a number.")
    else:
        port = int(text)
        name = describe(port)
        print(f"{port}: {name}")
        if name == "unknown":
            unknown.append(port)
        else:
            known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print("Unknown ports:", sorted(unknown))