"""The One-Liner Room: Funniest Programmer Joke.

Prints one original line of programmer comedy and writes it to
/output/entry.txt, the file the make.fun program/v1 harness grades.
"""

import os

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    print(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
