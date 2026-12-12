"""Write one honest wallet line for the make.fun entry."""

import os

LINE = (
    "Payday made me rich for 9 hours: $940 rent, $52 back to Dan from "
    "March, $19.99 for a gym you visit only in January, $38 'quick' "
    "sushi—now I'm guarding $4.38 and its receipt like they're my kids."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
