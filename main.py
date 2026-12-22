"""The mosquito files its review: one line, delivered as entry.txt."""

import os

# One line, mosquito voice, 94 characters inside the 100-character
# gate: a precise time, a specific corner of the room, the bite spot.
LINE = (
    "3:07 a.m. by the humming phone charger: I bit your left earlobe, "
    "the only table taking guests."
)


def deliver():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    deliver()
