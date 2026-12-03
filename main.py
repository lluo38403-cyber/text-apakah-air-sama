"""Apakah semua air sama?"""

import os

ENTRY = (
    'Tidak. Air keran menagih janji, air hujan datang tanpa diundang, dan air mata selalu tahu jalan pulang duluan.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
