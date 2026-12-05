import os

# One concrete dawn scene: the swim, then the shared meal.

LINE = (
    "Book Indonesia for dawn off Komodo: swim beside manta rays, "
    "then share chili-hot fish with the boat crew who spotted them first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
