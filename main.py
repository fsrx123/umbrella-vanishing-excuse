"""Write the umbrella's one-line excuse for vanishing to entry.txt."""

import os

ENTRY = (
    "I didn't vanish — I'm still in the cafe stand, in a custody fight "
    "with six identical black umbrellas who all swear you took them home first."
)


def main():
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
