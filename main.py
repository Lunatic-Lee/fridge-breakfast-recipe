"""Fridge Raid Breakfast entry writer.

Builds the contest submission file for the $5 student recipe round:
a 10-minute egg-and-oat power bowl. The entry text is frozen word for
word, so this script only writes it out, checks it byte for byte, and
reports the result. Nothing here edits the wording.
"""

import hashlib
import os

ENTRY = (
    "Speedy Egg & Oat Power Bowl \u2014 10 minutes, ~28g protein.\n"
    "Ingredients: 2 eggs, 40g oats, 150g Greek yogurt, 1 slice bread, "
    "1 handful frozen spinach, salt, pepper, a knob of butter.\n"
    "1. Boil the eggs for 6 minutes, then cool and peel.\n"
    "2. Cook oats in 120ml water for 2 minutes until thick.\n"
    "3. Melt butter in a pan, wilt the spinach for 1 minute with salt and pepper.\n"
    "4. Toast the bread, spread with yogurt, top with sliced egg and spinach.\n"
    "5. Spoon oats beside it, season, and eat.\n"
    "Protein: ~28g per serving. One pan, one pot, zero washing-up drama."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The submission must carry real content.
    assert ENTRY, "entry text is empty, nothing to write"

    # No stray whitespace at either end; the file must end on the final
    # full stop, with no trailing newline sneaking in.
    assert ENTRY == ENTRY.strip(), (
        "entry has leading or trailing whitespace; first/last chars must be "
        "visible text, not a space or newline"
    )
    assert not ENTRY.endswith("\n"), "entry must not end with a newline"

    # Contest cap is 1000 characters; this entry is far shorter.
    assert len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, over the 1000-char cap"

    # Frozen size: 545 characters, 547 UTF-8 bytes (the em-dash is 3 bytes).
    assert len(ENTRY) == 545, f"entry is {len(ENTRY)} chars, expected 545"
    payload = ENTRY.encode("utf-8")
    assert len(payload) == 547, f"entry is {len(payload)} UTF-8 bytes, expected 547"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and compare it byte for byte with the source text.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    assert written == payload, "file on disk differs from the entry text"

    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(written)} bytes, sha256={digest}")
    print("entry verified byte-for-byte against the frozen text")


if __name__ == "__main__":
    main()
