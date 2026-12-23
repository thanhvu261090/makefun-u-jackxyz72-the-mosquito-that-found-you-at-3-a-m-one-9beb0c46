"""A mosquito's one-line 3 a.m. review, delivered as entry.txt."""

import os

# The entry: 94 characters, told in the mosquito's own voice —
# a precise time, a specific spot in the room, and the bite itself.
LINE = (
    "3:07 a.m. by the humming phone charger: I bit your left earlobe, "
    "the only table taking guests."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
