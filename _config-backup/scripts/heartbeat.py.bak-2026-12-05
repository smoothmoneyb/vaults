"""Print a one-line heartbeat for the script-only cron job.

Waits up to 3 minutes for the internet first: when the laptop wakes and runs a missed
heartbeat, Wi-Fi can take a moment to reconnect, and Discord delivery would fail.
(Network wait added by Claude, 2026-11-27.)
"""

import socket
import time
from datetime import datetime


def wait_for_network(host="discord.com", minutes=3):
    deadline = time.monotonic() + minutes * 60
    while time.monotonic() < deadline:
        try:
            socket.getaddrinfo(host, 443)
            return
        except OSError:
            time.sleep(10)


def main():
    wait_for_network()
    now = datetime.now().astimezone()
    print(f"Hermes still awake — {now:%A, %Y-%m-%d %H:%M:%S %Z}")


if __name__ == "__main__":
    main()
