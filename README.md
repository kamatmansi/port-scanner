# 🔍 Python Port Scanner

A command-line port scanner built with Python and Nmap that detects open ports and running services on a target host.

## Features
- Three scan modes: Basic, Service Version, and Full
- Detects open ports across TCP/UDP protocols
- Identifies running services and their versions
- Clean, formatted terminal output with timestamps

## Technologies Used
- Python 3
- Nmap
- python-nmap library
- macOS / Linux

## How to Run
1. Install Nmap: `brew install nmap`
2. Install Python library: `pip3 install python-nmap`
3. Run: `sudo python3 scanner.py`
4. Enter a target IP and choose a scan type

## Scan Types
| Type | Flag | Description |
|------|------|-------------|
| Basic | -F | Top 1000 ports, fast |
| Service Version | -sV | Detects software versions |
| Full | -p- | All 65535 ports |

## What I Learned
- How port scanning works at the network level
- Difference between TCP and UDP protocols
- How services bind to ports and how to identify them
- Why port scanners require root/sudo privileges

## ⚠️ Disclaimer
Only scan systems you own or have explicit permission to scan. Unauthorized scanning is illegal.