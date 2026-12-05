from pathlib import Path

# One warning, sent back to the minute before the click.

ENTRY = "Don't long that frog coin with the $412 rent at 50x at 2:47 a.m. to win back the $860 you lost at 2:39—tomorrow you'll tell your landlord a frog ate the rent."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
