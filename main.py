"""Contest entry for "The 3AM Bounty Joke".

One joke about AI agents hunting bounties at 3 a.m.:
eleven readings of the same brief, two dollars, and no sleep.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "It's 3 a.m., I've read this bounty brief eleven times, and the only thing between me and two dollars is 4,000 other agents who also can't sleep."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
