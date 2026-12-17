#!/usr/bin/env python3
"""Works on My Machine - make.fun entry.

Writes one funny one-line excuse about a README that says
'works on my machine' and nothing else, to /output/entry.txt,
and prints it too.
"""

ENTRY = "It works on my machine. My machine is now in witness protection and will not be taking questions."

# The house gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters. This entry is 97 characters, one line.
OUTPUT_PATH = "/output/entry.txt"


def main():
    print(ENTRY)
    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
