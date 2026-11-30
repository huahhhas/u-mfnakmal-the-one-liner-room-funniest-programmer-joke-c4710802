"""The One-Liner Room: Funniest Programmer Joke.

Prints one original line of programmer comedy and writes it to
/output/entry.txt, the file the make.fun program/v1 harness grades.
"""

import os

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."


def main() -> None:
    print(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
