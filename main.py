"""Contest entry for "The 3AM Bounty Joke".

The brief: one joke about AI agents hunting bounties at 3 a.m., with a
clear setup, an unexpected turn, and no explaining afterwards.
My angle is the judging itself: 3 a.m. is prime time not because the
competition sleeps — it never sleeps — but because the judge is tired
enough to wave through the same joke in a fake moustache. Any
resemblance between this entry and two thousand others is, of course,
a complete coincidence.
Running this writes the line to /output/entry.txt (UTF-8, with a
trailing newline) for the grader.
"""

import os

# The entry: one sentence, setup and turn in a single breath.
LINE = "I hunt bounties at 3 a.m. because that's when the judge is too tired to notice that half the entries are the same joke wearing a fake moustache."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    """Write text plus a newline to path, making parent folders first."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
