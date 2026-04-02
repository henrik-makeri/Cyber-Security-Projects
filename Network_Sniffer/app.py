import argparse
import re
import subprocess
from pathlib import Path


ARP_ROW_PATTERN = re.compile(
    r"^\s*(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+"
    r"(?P<mac>(?:[0-9a-fA-F]{2}-){5}[0-9a-fA-F]{2})\s+"
    r"(?P<type>\w+)\s*$"
)


def load_arp_text(use_sample: bool) -> str:
    if use_sample:
        sample_path = Path(__file__).with_name("sample_arp_output.txt")
        return sample_path.read_text(encoding="utf-8")

    result = subprocess.run(
        ["arp", "-a"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def parse_devices(arp_text: str) -> list[dict[str, str]]:
    devices = []
    for line in arp_text.splitlines():
        match = ARP_ROW_PATTERN.match(line)
        if match:
            devices.append(match.groupdict())
    return devices


def print_devices(devices: list[dict[str, str]]) -> None:
    if not devices:
        print("No ARP devices found. Try --sample for a demo dataset.")
        return

    print(f"{'IP Address':<18} {'MAC Address':<20} {'Type':<10}")
    print("-" * 52)
    for device in devices:
        print(f"{device['ip']:<18} {device['mac']:<20} {device['type']:<10}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Display local ARP table devices.")
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Use the bundled sample ARP output instead of the live ARP cache.",
    )
    args = parser.parse_args()

    arp_text = load_arp_text(args.sample)
    devices = parse_devices(arp_text)
    print_devices(devices)


if __name__ == "__main__":
    main()
