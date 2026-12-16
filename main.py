"""The bed's own excuse, written to /output/entry.txt."""
import os

LINE = (
    "I warmed this spot all night, bribed the blanket, and hid your slippers "
    "from the cold floor - five more minutes, and we'll both pretend this "
    "hostage situation was your idea."
)
assert 1 <= len(LINE) <= 280 and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
