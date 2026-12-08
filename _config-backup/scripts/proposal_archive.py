"""Keep a copy of every skill edit and memory note Hermes proposes, even after it is
approved or rejected (approving or rejecting deletes the queue file).

Called by heartbeat.py (daily, 9 AM) and vault-backup.py (nightly, 11 PM), so a proposal
is captured if it sat in the queue at either moment. Copies land in
C:\\vaults\\_config-backup\\proposals, which the nightly backup commits to GitHub.
Never deletes or overwrites anything there. Brian's idea: let proposals pile up, then
look for the ones that keep coming back.
(Written by Claude, 2026-12-07.)
"""

import json
import os
from datetime import datetime
from pathlib import Path

HERMES_HOME = Path(os.environ.get("HERMES_HOME") or Path(__file__).resolve().parent.parent)
VAULTS = Path(os.environ.get("HERMES_VAULTS_DIR") or os.environ.get("HERMES_VAULTS") or "C:/vaults")
ARCHIVE = VAULTS / "_config-backup" / "proposals"

README = """# Hermes's proposals archive

Copies of every skill edit and memory note Hermes proposed for approval, captured by the
daily heartbeat and the nightly backup. They stay here after Brian approves or rejects
them, so recurring suggestions can be spotted over time. File names: date proposed,
kind (skills or memory), queue ID. The JSON is exactly what sat in Hermes's queue;
`scripts/pending_review.py` shows the format. Safe to delete.
"""


def archive_pending(hermes_home=HERMES_HOME, archive=ARCHIVE):
    """Copy queue files not archived yet. Returns how many were added."""
    added = 0
    known = None
    for kind in ("skills", "memory"):
        try:
            files = sorted(f for f in (Path(hermes_home) / "pending" / kind).glob("*.json")
                           if not f.name.startswith("."))
        except OSError:
            continue
        for f in files:
            if known is None:
                archive.mkdir(parents=True, exist_ok=True)
                readme = archive / "README.md"
                if not readme.exists():
                    readme.write_text(README, encoding="utf-8")
                known = {p.name.rsplit("_", 1)[-1] for p in archive.glob("*.json")}
            if f.name in known:  # already archived under this queue ID
                continue
            data = f.read_bytes()
            try:
                stamp = float(json.loads(data).get("created_at"))
                day = datetime.fromtimestamp(stamp).strftime("%Y-%m-%d")
            except Exception:
                day = datetime.now().strftime("%Y-%m-%d")
            (archive / f"{day}_{kind}_{f.name}").write_bytes(data)
            known.add(f.name)
            added += 1
    return added


if __name__ == "__main__":
    print(f"Archived {archive_pending()} new proposal(s) in {ARCHIVE}")
