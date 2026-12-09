#!/usr/bin/env python3
"""Advance the Alien Interstellar Data Centers shared count by one step.

Run by the scheduled GitHub Actions workflow every 5 minutes. Each center
moves forward ADVANCE_PER_RUN numbers inside its own blocks; when a center
finishes a block it moves to its next owned block 12 blocks later
(block_index += 12), so the 12 centers together tile every number exactly
once with no overlaps and no gaps.

ADVANCE_PER_RUN is exactly what the on-page display tick covers in one
5-minute interval: the pages display-tick at 1,000,000 per second per
center, and 1,000,000/sec x 300 sec = 300,000,000 per center per run
(3,600,000,000 combined per run, i.e. 12,000,000/sec combined), so the
shared count and the display tick stay in step.

This is bookkeeping for the shared count, not a measured machine speed.
The live climbing happens in the visitor's browser on each center page.
"""
import json
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_PATH = os.path.join(HERE, "state.json")
ADVANCE_PER_RUN = 300000000
HISTORY_KEEP = 12


def advance(state):
    block_size = state["block_size"]
    for c in state["centers"]:
        c["position"] += ADVANCE_PER_RUN
        while c["position"] >= block_size:
            c["position"] -= block_size
            c["completed_blocks"] += 1
            c["block_index"] += 12
    state["combined_covered"] = sum(
        c["completed_blocks"] * block_size + c["position"]
        for c in state["centers"]
    )
    return state


def main():
    with open(STATE_PATH, "r", encoding="utf-8") as f:
        state = json.load(f)
    advance(state)
    now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    state["last_advance_utc"] = now
    state["run_count"] = state.get("run_count", 0) + 1
    history = state.get("history", [])
    history.append({"utc": now, "combined": state["combined_covered"]})
    state["history"] = history[-HISTORY_KEEP:]
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.write("\n")
    os.replace(tmp, STATE_PATH)
    print("combined_covered=%d run=%d last=%s"
          % (state["combined_covered"], state["run_count"], now))
    for c in state["centers"]:
        print("center %d block %d position %d"
              % (c["center"], c["block_index"], c["position"]))


if __name__ == "__main__":
    main()
