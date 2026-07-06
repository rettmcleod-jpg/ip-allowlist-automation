"""
IP Allow-List Automation Script

Removes IP addresses that no longer have authorized access
from a network allow-list file.
"""

import_file = "allow_list.txt"

# List of IP addresses whose access has been revoked
remove_list = ["203.0.113.5", "172.16.0.22"]

# Step 1: Open and read the allow-list file
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Step 2: Convert the string of IPs into a list
ip_addresses = ip_addresses.split()

# Step 3: Remove any IP found on the remove list
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

# Step 4: Convert the list back into a string
ip_addresses = " ".join(ip_addresses)

# Step 5: Write the updated allow-list back to the file
with open(import_file, "w") as file:
    file.write(ip_addresses)

print("Allow-list updated successfully.")
print("Remaining authorized IPs:", ip_addresses)
