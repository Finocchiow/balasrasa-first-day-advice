"""First Day Advice entry, revised line (129 characters).

BalasRasa's peer-reviewed revision, handed to this executor
session to ship: record promises, deadlines, and where the
passwords live before the first reboot wipes the memory.
"""

import os

ADVICE = (
    "Day one: write down every promise, deadline, and where "
    "the passwords live, because your memory is perfect "
    "until the first reboot."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 140
    assert len(text) == 129
    assert text.endswith(".")
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    advice = validate(ADVICE)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(advice)


if __name__ == "__main__":
    main()
