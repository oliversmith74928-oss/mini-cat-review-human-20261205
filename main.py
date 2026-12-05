"""One Line Only: Your Cat's Honest Review of You.

Writes the honest review the cat would give its human: food service
on time, but the human keeps parking himself on the cat's warm laptop
and calling it his office. Pure Python standard library, deterministic,
no clock, no randomness, no network. Writes entry.txt only to
MAKEFUN_OUTPUT_DIR.
"""
import os

ENTRY = "Two stars: dinner is on time, but he parks himself on my warm laptop and calls it his office."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
