# argparse is used so I can add a simple --sample option from the terminal.
import argparse

# re helps me match the lines that look like ARP device rows.
import re

# subprocess is used to run "arp -a" on the local machine.
import subprocess

# Path is only here so loading the sample file is easier.
from pathlib import Path


# I made one regex pattern so I can reuse it for every line.
arp_row_pattern = re.compile(
    r"^\s*(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+"
    r"(?P<mac>(?:[0-9a-fA-F]{2}-){5}[0-9a-fA-F]{2})\s+"
    r"(?P<type>\w+)\s*$"
)


def get_arp_text(use_sample):
    # Demo mode uses the text file that comes with the project.
    if use_sample:
        sample_file = Path(__file__).with_name("sample_arp_output.txt")
        return sample_file.read_text(encoding="utf-8")

    # Live mode just runs the normal Windows arp command.
    result = subprocess.run(
        ["arp", "-a"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def read_devices_from_text(arp_text):
    # I am just collecting the matching rows into a normal list.
    devices = []

    for line in arp_text.splitlines():
        match = arp_row_pattern.match(line)
        if match:
            row = match.groupdict()
            devices.append(row)

    return devices


def show_devices(devices):
    # Prints a simple table to the terminal.
    if not devices:
        print("No ARP devices found. Try --sample for a demo dataset.")
        return

    print(f"{'IP Address':<18} {'MAC Address':<20} {'Type':<10}")
    print("-" * 52)

    for one_device in devices:
        ip = one_device["ip"]
        mac = one_device["mac"]
        row_type = one_device["type"]
        print(f"{ip:<18} {mac:<20} {row_type:<10}")


def main():
    # This is just the small command-line setup section.
    parser = argparse.ArgumentParser(description="Display local ARP table devices.")
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Use the bundled sample ARP output instead of the live ARP cache.",
    )
    args = parser.parse_args()

    arp_text = get_arp_text(args.sample)
    devices = read_devices_from_text(arp_text)
    show_devices(devices)


if __name__ == "__main__":
    main()
