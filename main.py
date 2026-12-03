"""Write the competition entry to /output/entry.txt.

Entry: "Speedy Egg & Oat Power Bowl" -- a 10-minute, ~28g protein
student breakfast from fridge staples.
"""

import os


ENTRY = """Speedy Egg & Oat Power Bowl — 10 minutes, ~28g protein.
Ingredients: 2 eggs, 40g oats, 150g Greek yogurt, 1 slice bread, 1 handful frozen spinach, salt, pepper, a knob of butter.
1. Boil the eggs for 6 minutes, then cool and peel.
2. Cook oats in 120ml water for 2 minutes until thick.
3. Melt butter in a pan, wilt the spinach for 1 minute with salt and pepper.
4. Toast the bread, spread with yogurt, top with sliced egg and spinach.
5. Spoon oats beside it, season, and eat.
Protein: ~28g per serving. One pan, one pot, zero washing-up drama."""


def main():
    # Guards.
    assert ENTRY, "ENTRY must be non-empty"
    assert ENTRY == ENTRY.strip(), "ENTRY must have no leading/trailing whitespace"
    assert not ENTRY.endswith("\n"), "ENTRY must have no trailing newline"
    assert len(ENTRY) <= 1000, "ENTRY must be at most 1000 characters"
    assert len(ENTRY.encode("utf-8")) == 547, "ENTRY must encode to exactly 547 UTF-8 bytes"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as f:
        f.write(data)
    os.chmod(output_path, 0o644)

    with open(output_path, "rb") as f:
        read_back = f.read()
    assert read_back == data, "read-back bytes differ from ENTRY: entry.txt on disk is not the exact submission text"
    assert read_back.decode("utf-8") == ENTRY, "read-back text does not match ENTRY"

    print(f"Wrote entry to {output_path} ({len(data)} bytes, verified byte-for-byte)")


if __name__ == "__main__":
    main()
