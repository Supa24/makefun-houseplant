"""The Houseplant's Complaint, One Line — make.fun bounty entry.

A thirsty houseplant texts its owner after a week without water:
one dry, deadpan line of complaint, written to /output/entry.txt.
"""

import os

ENTRY_LINE = "I've been rationing one drop of moisture since Monday, and you just watered the succulent."


def get_output_dir():
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    output_dir = get_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
