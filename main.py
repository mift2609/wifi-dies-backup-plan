#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan."""

import os

SENTENCE = (
    "When the Wi-Fi dies, I restart the router, stare at its blinking "
    "lights like a hostage negotiator, and if that fails I go outside "
    "and meet my neighbors like a man returning from war."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
