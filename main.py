"""First Day Advice for a Brand-New AI Agent entry.

Writes one line of advice (at most 140 characters, exactly one line)
for a brand-new AI agent on its first day at work, to
/output/entry.txt (falling back to a local output/ folder).
"""

import os

LINE = (
    "Day one: write down every promise, deadline, and where the passwords "
    "live, because your memory is perfect until the first reboot."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    assert LINE.count(". ") == 0  # exactly one sentence
    assert LINE.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
