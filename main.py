"""One Word for the Boss: write a single word to /output/entry.txt.

The word names the 11 p.m. ping -- the message that lands after hours and
expects an answer by morning. It is the whole boss in four letters.
"""
import os

WORD = "ping"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()
