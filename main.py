"""Funniest CAPTCHA One-Liner: writes one line to /output/entry.txt."""

import os

# 115 characters, one line.
TEXT = "Select all images with a boat. There is no boat. There has never been a boat. This is how I learn who panics first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
