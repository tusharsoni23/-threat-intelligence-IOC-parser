import re
import json

# ---------------------------------
# 1. Read threat data
# ---------------------------------

with open("threat_data.txt", "r") as file:
    lines = file.readlines()


# ---------------------------------
# 2. Create patterns
# ---------------------------------

# Pattern for IPv4 addresses
ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

# Pattern for domains
domain_pattern = r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b"


# ---------------------------------
# 3. Create empty lists
# ---------------------------------

ip_addresses = []
domains = []


# ---------------------------------
# 4. Extract IPs and domains
# ---------------------------------

for line in lines:

    # Find IP addresses
    ips = re.findall(ip_pattern, line)

    for ip in ips:
        ip_addresses.append(ip)

    # Find domains
    found_domains = re.findall(domain_pattern, line)

    for domain in found_domains:
        domains.append(domain)


# ---------------------------------
# 5. Remove duplicate values
# ---------------------------------

ip_addresses = list(set(ip_addresses))
domains = list(set(domains))


# ---------------------------------
# 6. Create IOC list
# ---------------------------------

iocs = ip_addresses + domains


# ---------------------------------
# 7. Create structured data
# ---------------------------------

threat_data = {
    "ip_addresses": ip_addresses,
    "domains": domains,
    "iocs": iocs
}


# ---------------------------------
# 8. Save data as JSON
# ---------------------------------

with open("structured_threat_data.json", "w") as file:
    json.dump(threat_data, file, indent=4)


# ---------------------------------
# 9. Display results
# ---------------------------------

print("Threat Intelligence Extraction Complete!")
print("----------------------------------------")

print("IP Addresses Found:")
for ip in ip_addresses:
    print(ip)

print("\nDomains Found:")
for domain in domains:
    print(domain)

print("\nTotal IPs:", len(ip_addresses))
print("Total Domains:", len(domains))
print("Total IOCs:", len(iocs))

print("\nData saved to structured_threat_data.json")