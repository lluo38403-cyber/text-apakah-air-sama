"""Apakah semua air sama? Tidak — each water keeps its own promise.

Tap water collects promises, rain arrives uninvited, tears know the way home."""

ENTRY = "Tidak. Air keran menagih janji, air hujan datang tanpa diundang, dan air mata selalu tahu jalan pulang duluan."

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    return ENTRY + "\n"


def main():
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
