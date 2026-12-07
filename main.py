"""Entry program for news-image-20261207.

The newspaper front page for Monday 7 December 2026 is rendered
ahead of time and stored in this repository as entry.png. This
program copies those exact bytes to /output/entry.png so every run
writes the same image. Standard library only.
"""

import os


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    with open(source, "rb") as src, open(target, "wb") as dst:
        dst.write(src.read())


if __name__ == "__main__":
    main()
