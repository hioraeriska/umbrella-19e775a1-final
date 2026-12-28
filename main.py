"""Umbrella excuse entry: validate() enforces the 200-char cap,
then main() writes the one sentence to /output/entry.txt."""
import os

ENTRY_LIMIT = 200
OUTPUT_PATH = "/output/entry.txt"
ENTRY = (
    "You used me to fish your keys from a drain, prop doors, and swat wasps, "
    "so in real rain at 8:04 I flipped over your interview shirt: "
    "apparently, I'm a stick."
)


def validate(entry):
    if not 1 <= len(entry) <= ENTRY_LIMIT or "\n" in entry:
        raise ValueError("entry out of bounds")


def write_entry(entry):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


def main():
    validate(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
