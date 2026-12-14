"""Professional Courtesy — one-line oversleeping excuse entry."""

import os

LINE = (
    "I dreamed I was already at work, and my alarm clock, out of "
    "professional courtesy, let me finish the shift."
)


def main() -> None:
    # The whole entry is the single sentence above (107 of 120 chars):
    # the alarm clock politely refused to interrupt a dream shift.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
