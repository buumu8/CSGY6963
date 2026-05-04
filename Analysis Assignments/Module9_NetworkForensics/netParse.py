import sys
from pathlib import Path
from datetime import datetime, timezone
import ipaddress
import csv

if len(sys.argv) != 2:
    print("Error! - No Log File Specified!")
    sys.exit(1)

filename = sys.argv[1]
file_path = Path(filename)

if not file_path.is_file():
    print("Error! - File Not Found!")
    sys.exit(1)

print(f"Source File: {file_path}")

# 1337, 1338, 1339, & 1340
# 0 ● Time connection established (standard epoch value)
# 1 ● Source IP
# 2 ● Destination IP
# 3 ● Source Port
# 4 ● Destination Port
# 5 ● Bytes sent (source to destination)
# 6 ● Bytes received (destination to source)
# 7 ● Total bytes transferred
# internal subnet 10.10.10.0/24
# an internal IP address with at least one connection to an external IP on one of the four ports mentioned above infected

with open(file_path, mode="r", newline="") as file:
    reader = csv.reader(file)
    # Use next(reader) to skip the header row if necessary
    infectedIPs = set()
    c2servers = set()
    c2total = {}
    firstConnected = ""
    for row in reader:
        t, sip, dip, sp, dp, bs, br, tbt = row
        if sip.startswith("10.10.10.") and dp in ["1337", "1338", "1339", "1340"]:
            infectedIPs.add(sip)
            c2servers.add(dip)
            c2total[dip] = c2total.get(dip, 0) + int(bs)
            if not len(firstConnected):
                firstConnected = t

    print(f"Systems Infected: {len(infectedIPs)}")
    infectedIPs = list(infectedIPs)
    infectedIPs.sort(key=ipaddress.ip_address)
    print(f"Infected System IPs: {infectedIPs}")

    print(f"C2 Servers: {len(c2servers)}")
    c2servers = list(c2servers)
    c2servers.sort(key=ipaddress.ip_address)
    print(f"C2 Server IPs: {c2servers}")

    dt = datetime.fromtimestamp(timestamp=int(firstConnected), tz=timezone.utc)

    print(f"First C2 Connection: {dt.strftime('%Y-%b-%d %H:%M:%S UTC')}")

    c2total = sorted(c2total.items(), key=lambda item: item[1], reverse=True)

    print(f"C2 Data Totals: {c2total}")
