"""Umbrella excuse entry (cap 200 chars): writes /output/entry.txt."""
import os

ENTRY = (
    "You used me to fish your keys from a drain, prop doors, and swat wasps, "
    "so in real rain at 8:04 I flipped over your interview shirt: "
    "apparently, I'm a stick."
)


def main():
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry out of bounds")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
