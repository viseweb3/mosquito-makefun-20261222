"""The Mosquito That Found You at 3 A.M.: One Line — one line, written exactly, no trailing newline."""
import os

ENTRY = '3 a.m. behind your bedroom curtain: I bit your dangling ankle, the room service you left out.'
assert 1 <= len(ENTRY) <= 100, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip()

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
