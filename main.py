"""Entry for the make.fun bounty: One Line: The Funniest Excuse for Being Late.

Writes a single one-line excuse to /output/entry.txt, falling back to
./entry.txt when /output cannot be created or written.
"""

import os

EXCUSE = (
    "Sorry I'm late, a toddler on the bus promoted me to snack "
    "supervisor and the team needed me."
)


def write_entry():
    """Write the excuse line, preferring /output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = os.path.join("/output", "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        return target
    except OSError:
        target = os.path.join(".", "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
        return target


def main():
    """Program entry point."""
    write_entry()


if __name__ == "__main__":
    main()
