import os

OPENING = "Day 66: His card was charged in two cities at once."
ACTION = "I froze the real one."
PUNCH = "The thief's dinner went through fine."

def build_entry():
    return " ".join([OPENING, ACTION, PUNCH])

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())

if __name__ == "__main__":
    main()
