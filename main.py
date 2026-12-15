"""The fridge texts at 3AM: one dry, needy, observant line."""

import os

ENTRY = (
    "It's 3:07 a.m. You opened me 4 times, ate shredded cheese straight "
    "from the bag, and called it 'checking.' I saw everything."
)
LIMIT = 160


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)}/{LIMIT} chars)")


if __name__ == "__main__":
    main()
