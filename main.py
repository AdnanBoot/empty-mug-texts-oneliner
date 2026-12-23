"""What Your Empty Mug Texts You at 3 PM.

Writes one text message from an empty desk mug to /output/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "hey, it's your mug. 3pm, i'm empty, and i can see you "
    "reaching for a soda. don't do it. i didn't raise you "
    "to cheat on me with a can."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry must be 1-160 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
