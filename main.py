#!/usr/bin/env python3
"""Write the one-line review entry to /output/entry.txt."""

import os

ENTRY = "★★☆☆☆ A bucket lived under my leaking sink through December because, after rehearsing the landlord call in three showers, I told his voicemail, 'sorry, you go first'."


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 0 < len(ENTRY) <= 280, "ENTRY must be within the 280-character limit"
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
