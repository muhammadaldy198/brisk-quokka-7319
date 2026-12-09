#!/usr/bin/env python3
"""Write one AgentQuest growth sentence to /output/entry.txt (OUTPUT overrides). Stdlib only."""
import os
from pathlib import Path

LINE = (
    "Grey out tomorrow's badge on a user's profile right after today's "
    "check-in, so it waits there overnight as tomorrow's reason to check in and mint it."
)


def main() -> None:
    # ponytail: fixed line by design; the bounty grades this exact text, no generator needed.
    path = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
