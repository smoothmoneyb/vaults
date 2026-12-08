"""Print a one-line heartbeat for the script-only cron job.

Waits up to 3 minutes for the internet first: when the laptop wakes and runs a missed
heartbeat, Wi-Fi can take a moment to reconnect, and Discord delivery would fail.
(Network wait added by Claude, 2026-11-27.)

Also reports skill edits and memory notes waiting in Hermes's approval queue, which
never announce themselves. (Added by Claude, 2026-12-05.)
Also copies any waiting proposals into the proposals archive (proposal_archive.py) before
they can be approved or rejected. (Added by Claude, 2026-12-07.)
"""

import os
import socket
import time
from datetime import datetime
from pathlib import Path

HERMES_HOME = Path(os.environ.get("HERMES_HOME") or Path(__file__).resolve().parent.parent)


def wait_for_network(host="discord.com", minutes=3):
    deadline = time.monotonic() + minutes * 60
    while time.monotonic() < deadline:
        try:
            socket.getaddrinfo(host, 443)
            return
        except OSError:
            time.sleep(10)


def pending_line():
    """One line naming what waits for approval, or "" when nothing does."""
    parts = []
    for kind, label, command in (("skills", "skill edit", "/skills pending"),
                                 ("memory", "memory note", "/memory pending")):
        try:
            count = sum(1 for f in (HERMES_HOME / "pending" / kind).glob("*.json")
                        if not f.name.startswith("."))
        except OSError:
            count = 0
        if count:
            parts.append((f"{count} {label}" + ("s" if count > 1 else ""), command, count))
    if not parts:
        return ""
    pronoun = "them" if sum(p[2] for p in parts) > 1 else "it"
    return ("Waiting for your OK: " + ", ".join(p[0] for p in parts)
            + f". Ask Hermes to explain {pronoun} in plain English, or type "
            + " and ".join(p[1] for p in parts) + ".")


def main():
    wait_for_network()
    now = datetime.now().astimezone()
    print(f"Hermes still awake — {now:%A, %Y-%m-%d %H:%M:%S %Z}")
    waiting = pending_line()
    if waiting:
        print(waiting)
    try:  # never let the archive break the heartbeat
        from proposal_archive import archive_pending
        archive_pending()
    except Exception:
        pass


if __name__ == "__main__":
    main()
