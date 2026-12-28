import os

ENTRY = "You used me to fish your keys from a drain, prop doors, and swat wasps, so in real rain at 8:04 I flipped over your interview shirt: apparently, I'm a stick."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
