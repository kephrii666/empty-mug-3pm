"""Empty Mug, 3 PM: One Text, 160 Characters entry."""

import os

LINE = "u up? it's your mug. it's 3pm, i'm bone dry, and i just watched you drink water from a bottle like i mean nothing to you. refill me. please."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
