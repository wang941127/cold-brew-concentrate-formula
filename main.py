"""Cold brew concentrate recipe entry for a make.fun bounty."""

import os

RECIPE = (
    "Stir 120g coffee, ground like sea salt, into 600g cold water; "
    "steep covered 14h at room temp, strain, dilute 1:2. "
    "Secret: rinse grounds 10s first—bitter dust never steeps."
)
CAP = 180


def emit() -> None:
    """Write the single recipe line where the judge reads it."""
    assert RECIPE.strip() == RECIPE and "  " not in RECIPE
    assert "\n" not in RECIPE and "\r" not in RECIPE
    assert len(RECIPE) <= CAP, len(RECIPE)
    for token in ("120g", "600g", "14h", "1:2"):
        assert token in RECIPE, token
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    emit()
