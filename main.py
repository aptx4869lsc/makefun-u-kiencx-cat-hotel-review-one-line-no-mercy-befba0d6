#!/usr/bin/env python3
import os

TEXT = "Five stars: the bed is mine, the food arrives on time, and the staff only exist when I need them."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
