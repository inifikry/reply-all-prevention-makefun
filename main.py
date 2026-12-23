"""Write the empty mug's 3 PM refill text to /output/entry.txt."""

import os

# 120 characters, inside the 160-character gate.
LINE = (
    "hey. it's 3pm, i'm empty, and you've read that email four times. "
    "refill me before you reply-all something you'll regret."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
