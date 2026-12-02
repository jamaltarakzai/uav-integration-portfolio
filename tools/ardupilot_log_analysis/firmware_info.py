#!/usr/bin/env python3
"""Show the firmware identity of an ArduPilot DataFlash log (.bin).

Prints the VER message (firmware version, board type, git hash) and the
MSG text messages that the firmware wrote at boot and during the flight.

Usage:
    python3 firmware_info.py LOGFILE
"""

import argparse
import sys
from pathlib import Path

from pymavlink import mavutil


def read_firmware_info(log_path):
    """Return (ver, messages).

    ver      -- dict with the fields of the first VER message, or None
    messages -- list of (time_s, text) tuples from MSG messages
    """
    log = mavutil.mavlink_connection(str(log_path))
    ver = None
    messages = []
    while True:
        msg = log.recv_match(type=["VER", "MSG"])
        if msg is None:
            break
        if msg.get_type() == "VER" and ver is None:
            ver = msg.to_dict()
        elif msg.get_type() == "MSG":
            messages.append((msg.TimeUS / 1e6, msg.Message))
    return ver, messages


def main():
    parser = argparse.ArgumentParser(
        description="Show firmware version and text messages from an ArduPilot .bin log.")
    parser.add_argument("log", type=Path, help="path to the .bin log file")
    args = parser.parse_args()

    if not args.log.is_file():
        sys.exit(f"Error: file not found: {args.log}")

    ver, messages = read_firmware_info(args.log)

    print("=== VER (firmware identity) ===")
    if ver is None:
        print("No VER message in this log.")
    else:
        for key, value in ver.items():
            if key != "mavpackettype":
                print(f"{key:<8} {value}")

    print(f"\n=== MSG ({len(messages)} text messages) ===")
    for time_s, text in messages:
        print(f"{time_s:9.2f} s  {text}")


if __name__ == "__main__":
    main()