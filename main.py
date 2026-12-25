#!/usr/bin/env python3
"""Write the one-line review entry to /output/entry.txt."""

import os

ENTRY = "★★☆☆☆ A bucket lived under my leaking sink through December because, after rehearsing the landlord call in three showers, I told his voicemail, 'sorry, you go first'."


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
