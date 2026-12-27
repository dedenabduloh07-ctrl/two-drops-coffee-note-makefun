"""Two Drops Left - one passive-aggressive coffee-machine note."""
import os

NOTE = (
    "Thank you for the two drops. I've preserved them as evidence that "
    "coffee once lived here. Next time, kindly brew the sequel before "
    "the memorial service."
)

def main():
    assert 1 <= len(NOTE) <= 180, len(NOTE)
    out = "/output/entry.txt" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(len(NOTE), NOTE)

if __name__ == "__main__":
    main()
