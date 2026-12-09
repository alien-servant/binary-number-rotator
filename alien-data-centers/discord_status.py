#!/usr/bin/env python3
"""Post one short status line to Discord — only when the workflow secret exists.

The webhook URL comes ONLY from the DISCORD_WEBHOOK_URL environment variable,
which the GitHub Actions workflow fills from the repository secret of the
same name. It is never printed, logged, or stored anywhere by this script.
When the variable is empty or absent, this script exits 0 having done nothing.
The center pages themselves never post to Discord.
"""
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_PATH = os.path.join(HERE, "state.json")


def main():
    url = os.environ.get("DISCORD_WEBHOOK_URL", "")
    if not url:
        print("no Discord webhook configured; skipping post")
        return 0
    with open(STATE_PATH, "r", encoding="utf-8") as f:
        state = json.load(f)
    parts = []
    for c in state["centers"]:
        parts.append("DC%d block #%d" % (c["center"], c["block_index"]))
    text = ("ALIEN INTERSTELLAR DATA CENTERS — combined Yen covered: %s. "
            "%s. Shared count advanced %s."
            % ("{:,}".format(state["combined_covered"]),
               "; ".join(parts),
               state.get("last_advance_utc") or "unknown time"))
    payload = json.dumps({"content": text}).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            print("discord post status:", resp.status)
    except Exception as exc:
        # Never print the URL or the response body; just the failure kind.
        print("discord post failed:", type(exc).__name__, file=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
