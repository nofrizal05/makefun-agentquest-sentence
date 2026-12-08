#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence proposing a weekly duo badge: each friend can mint it
only after both check in on the same three days, so each user reminds the
other to return and neither wants to waste the other's effort.
"""

import os
from pathlib import Path

SENTENCE = (
    "Add a weekly duo badge to AgentQuest that each friend can mint only "
    "after both check in on the same three days, so each user reminds the "
    "other to return and neither wants to waste the other's effort."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
