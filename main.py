"""Entry for The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Revision note: the deadpan punchline stays last — the clock has already
drafted the traffic excuse before revealing the 12-minute walk.
"""

import os

ENTRY = (
    "Fifth snooze. I've drafted 'traffic was brutal' for your 8 a.m. meeting. "
    "You live a 12-minute walk from work."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
