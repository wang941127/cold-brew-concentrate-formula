import os

LINE = "Stir 120g coffee, ground like sea salt, into 600g cold water; steep covered 14h at room temp, strain, dilute 1:2. Secret: rinse grounds 10s first—bitter dust never steeps."
MAX_CHARS = 180


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "120g" in LINE and "600g" in LINE and "14h" in LINE and "1:2" in LINE, "recipe must state grams, steep time and dilution"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
