# IP Allow-List Automation Script

A Python script that automates a real analyst task: reviewing a network allow-list and removing IP addresses that no longer have authorized access to restricted systems.

## Problem

In a security operations context, allow-lists (lists of IP addresses permitted to access sensitive resources) need regular maintenance. Manually cross-referencing a list of addresses to revoke against a full allow-list is slow and error-prone at scale. This script automates that process.

## What it does

1. Reads an existing allow-list from a text file (`allow_list.txt`)
2. Converts the raw text into a structured list of IP addresses
3. Iterates through a separate "remove list" of addresses whose access has been revoked
4. Removes any matching addresses from the allow-list
5. Writes the cleaned, updated list back to the file

## Skills demonstrated

- File I/O in Python (`open`, context managers)
- String parsing and list manipulation (`.split()`, `.join()`)
- Iterative logic and conditional checks
- Practical security operations thinking (access revocation, least privilege maintenance)

## Example

**Before (`allow_list.txt`):**
```
192.168.1.10 203.0.113.5 10.0.0.8 172.16.0.22
```

**Remove list:** `203.0.113.5, 172.16.0.22`

**After:**
```
192.168.1.10 10.0.0.8
```

## How to run

```bash
python allowlist_updater.py
```

## What I'd improve next

- Add input validation to confirm entries are properly formatted IP addresses
- Support CIDR ranges, not just individual IPs
- Add logging so every removal is recorded with a timestamp for audit purposes

## Background

Built as part of the Google Cybersecurity Certificate (Automate Cybersecurity Tasks with Python), adapted here as a standalone portfolio project.
