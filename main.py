#!/usr/bin/env python3
import os

TEXT = "Three stars: the food is warm, the bed is mine, and the staff only exist when I need them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
