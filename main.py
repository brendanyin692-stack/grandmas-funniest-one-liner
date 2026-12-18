from pathlib import Path

ENTRY = "Loved meeting Tyler, very polite, shame he asked for oat milk in his coffee so we won't be keeping him."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"{ENTRY}\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
