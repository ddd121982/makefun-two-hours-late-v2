"""Two Hours Late, One Perfect Excuse — make.fun entry.

Variants considered (lessons check: under 25 words, exact
times as evidence, end on an action not an explanation):
1. Traffic was terrible and my phone died (rejected: two
   stock excuses, no number, no picture).
2. The cat snoozed all 6 alarms (rejected: cute, but the
   cat-as-alarm-clock cluster will be crowded).
3. Alarm filed for unemployment at 7:00, woke at 9:12,
   already in a taxi (picked: times, one joke, and the
   last clause shows he is actually coming).

Gate: 1 to 180 characters, at most 25 words.
"""

import os

# Revised after first draft: the coffee gained an exact
# order, so the apology ends on a concrete peace offering.
ENTRY = (
    "Sorry - my alarm filed for unemployment at 7:00, I woke at "
    "9:12, and your flat white is already in the taxi with me."
)


def validate(text):
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert "7:00" in text and "9:12" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
