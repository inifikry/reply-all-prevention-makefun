"""Write the empty mug's 3 PM refill text to /output/entry.txt.

The message is fixed; this module only ensures the output directory
exists and writes the line exactly as defined below.
"""

import os

# The mug's text message: 120 characters, inside the 160-character gate.
# Split across two literals for readability; the joined string is unchanged.
LINE = (
    "hey. it's 3pm, i'm empty, and you've read that email four times. "
    "refill me before you reply-all something you'll regret."
)


def main():
    """Create /output if needed and write LINE to entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
