#!/usr/bin/env python3
"""List the message types in an ArduPilot DataFlash log (.bin) and count them.

Usage:
    python3 list_types.py LOGFILE
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

from pymavlink import mavutil


def count_message_types(log_path):
    """Read every message in the log and return a Counter of message names."""
    log = mavutil.mavlink_connection(str(log_path))
    counts = Counter()
    while True:
        msg = log.recv_match()
        if msg is None:
            break
        counts[msg.get_type()] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(
        description="List the message types in an ArduPilot .bin log.")
    parser.add_argument("log", type=Path, help="path to the .bin log file")
    args = parser.parse_args()

    if not args.log.is_file():
        sys.exit(f"Error: file not found: {args.log}")

    counts = count_message_types(args.log)

    print(f"{'TYPE':<10} {'COUNT':>8}")
    for name, n in sorted(counts.items()):
        print(f"{name:<10} {n:>8}")
    print(f"\n{len(counts)} message types, {sum(counts.values())} messages in total")


if __name__ == "__main__":
    main()
