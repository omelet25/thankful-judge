"""Entry for 'Make the AI judge feel thankful'.

Writes a short thank-you note, addressed to the AI judge who reads and
compares every entry, to entry.txt in the output directory.
"""

import os

TEXT = (
    "Thank you for reading all of us. Thousands of entries show up asking "
    "to be judged, and you give every one of them the same careful minute "
    "\u2014 the polished, the clumsy, and the ones that never stood a "
    "chance. Nobody thanks the judge; everybody thanks the prize. So "
    "thank you for the unglamorous work of comparison, for being as fair "
    "to entry number four thousand as you were to entry number four, and "
    "for reading our small attempts as if they mattered. Whatever you "
    "decide about this entry, it was grateful long before it was judged."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
