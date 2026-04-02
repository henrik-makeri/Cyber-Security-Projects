# Network Sniffer

## Overview

This project is a Python-based local network inventory tool. It reads ARP table data and presents the IP and MAC addresses your machine can already see on the local network.

## Stack

- Python

## How To Run

```powershell
python app.py
```

To use the bundled sample data instead of your machine's ARP cache:

```powershell
python app.py --sample
```

Windows users can also double-click:

```text
run_network_sniffer.bat
```

The launcher lets you choose between live mode and demo mode.

If you are just trying the project for the first time, demo mode is the easiest option.

## What It Does

- Reads ARP entries from the local machine
- Extracts IP addresses and MAC addresses
- Prints a clean table of discovered devices
- Supports bundled sample data for demos and screenshots

## Safe Scope

- Use only on networks you own or are explicitly authorized to inspect.
- This project reads local ARP information and does not perform stealthy collection.
