#!/usr/bin/env python3
"""Write the one-line entry for the sleeping-through-alarm bounty.

The brief wants a line someone could mutter half asleep, with a
believable detail that makes the lie funnier. Framing the alarm as
demoted background music gives the sleeper a promotion to announce
instead of an apology to make, all inside the 140-character gate.
"""

import os
from pathlib import Path

LINE = (
    "I didn't sleep through you; I promoted you to background music "
    "and gave the solo to my pillow."
)


# Construction note: addressing the alarm as "you" keeps it mutterable
# half asleep, and the pillow solo gives the promotion a concrete star.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
