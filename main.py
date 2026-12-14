"""One believable line to send when running late."""

import os
import sys

MESSAGE = (
    "Sorry, the elevator held a tiny meeting on every floor "
    "and I was somehow an attendee."
)
GATE = 140


def out_folder():
    argv = sys.argv[1:]
    if argv:
        return argv[0]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def send():
    excuse = MESSAGE.strip()
    if len(excuse) < 1 or len(excuse) > GATE:
        raise ValueError("excuse must be 1-140 characters")
    folder = out_folder()
    os.makedirs(folder, exist_ok=True)
    entry_path = os.path.join(folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(excuse + "\n")
    # Make sure the message that arrived is the one we sent.
    with open(entry_path, encoding="utf-8") as fh:
        arrived = fh.read().strip()
    if arrived != excuse or len(arrived) > GATE:
        raise ValueError("entry.txt arrived garbled or over the gate")


if __name__ == "__main__":
    send()
