# port_report.py
#Classification of input network ports based on official IANA ranges, including boundary values.



start_port = int(input("Start port: "))
end_port = int(input("End port: "))
ports_checked = 0

for port in range(start_port, end_port + 1):
    ports_checked += 1
    if port <= 1023:
        category = "system"
    elif port <= 49151:
        category = "user"
    else:
        category = "dynamic"
    print(f"{port}: {category}")

print(f"Ports checked: {ports_checked}")
