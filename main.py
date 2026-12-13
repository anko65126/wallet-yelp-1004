"""A worn-out wallet reviews its owner, one star at a time."""

import os

REVIEW = (
    "One star. He opens me 11 times a day like the balance might change "
    "out of guilt, then pays $14 for coffee with the card he swore was "
    "for emergencies only. Apparently I am the emergency now."
)


def write_review() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    write_review()
