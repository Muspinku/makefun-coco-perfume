"""Second-Wrist Coco: an inspired-by DIY perfume recipe entry.

This small standard-library program writes one original, beginner
friendly roll-on recipe to ``entry.txt``.  The blend is inspired by the
publicly described note pyramid of Coco Mademoiselle, but it is not
Chanel's commercial formula and does not claim to be a 1:1 dupe.

The recipe is designed for a home maker with ordinary essential oils,
oil-soluble fragrance oils, a 10 ml roll-on bottle, and fractionated
coconut oil.  It needs no laboratory equipment and no long maceration.
"""

import os
from pathlib import Path


# The entry is stored one recipe line at a time so the structure stays
# readable in source while the joined text remains exactly the entry.
ENTRY_LINES = [
    "Second-Wrist Coco — inspired-by roll-on (not Chanel's formula)",
    "Make 10 ml: 30 drops scent (~1.5 ml, 15%) + fractionated coconut oil to fill.",
    "Base first: 3 patchouli EO, 1 vetiver EO, 3 oil-soluble vanilla FO, 5 white musk FO.",
    "Heart next: 4 May rose FO, 3 jasmine FO, 2 lychee FO.",
    "Top last: 5 Sicilian orange EO, 4 bergamot FCF EO (skin-safe, low sun risk).",
    "Add carrier, cap, roll between palms 30 seconds; rest overnight if you can, use today if not.",
    "Patch-test inner elbow; wait 24h. Never use watery baking vanilla in oil.",
    "Fresh twist: roll one stripe per wrist, wait 10 minutes, add a second dot only on the left—citrus lifts first, rose-musk blooms after.",
    "Label it honestly, store away from sun, and remake in small batches so the orange stays bright.",
]

# Joining with single newlines gives the exact submitted text: nine
# lines, eight newline characters, and no trailing newline.
ENTRY = "\n".join(ENTRY_LINES)

# Every public note in the brief must appear explicitly in the recipe.
# Keeping the list in code makes the validation easy to audit.
REQUIRED_NOTES = [
    "orange",
    "bergamot",
    "rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "musk",
]

# The competition gate allows from 1 through 800 characters.
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 800

# This champion was counted by hand, line by line, including the eight
# newline characters between its nine lines.
EXPECTED_ENTRY_LENGTH = 755


def periksa_takaran(entry):
    # Pemeriksaan takaran: resep harus menyebut angka kunci yang sama
    # dengan yang dijanjikan ke juri, supaya tidak ada selisih diam-diam.
    wajib = ["30 drops", "1.5 ml", "15%"]
    for kata in wajib:
        if kata not in entry:
            raise ValueError(f"Entry must mention {kata!r} in the recipe")
    # Urutan lapisan harus Base dulu, lalu Heart, lalu Top,
    # karena urutan itu yang menjelaskan cara racikan dibangun.
    posisi_base = entry.find("Base")
    posisi_heart = entry.find("Heart")
    posisi_top = entry.find("Top")
    if posisi_base < 0 or posisi_heart < 0 or posisi_top < 0:
        raise ValueError("Entry must name Base, Heart, and Top layers")
    if not (posisi_base < posisi_heart < posisi_top):
        raise ValueError("Entry layers must appear as Base, Heart, Top")
    return True


def validate_entry(entry):
    periksa_takaran(entry)
    """Validate the entry length and required note words.

    Args:
        entry: The complete recipe text to check.

    Raises:
        ValueError: If the text is outside the 1-800 character gate,
            differs from the counted champion length, has a trailing
            newline, or misses one of the nine required notes.
    """
    length = len(entry)

    # First enforce the broad competition gate.
    if not MIN_ENTRY_LENGTH <= length <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"Entry must be 1-800 characters; got {length}."
        )

    # Then enforce the exact counted length of this champion recipe.
    if length != EXPECTED_ENTRY_LENGTH:
        raise ValueError(
            f"Entry must be exactly {EXPECTED_ENTRY_LENGTH} characters; "
            f"got {length}."
        )

    # The output file must not end with a newline character.
    if entry.endswith("\n"):
        raise ValueError("Entry must not end with a newline.")

    # Note matching is case-insensitive so capitalised ingredient
    # names in the recipe still satisfy the checklist.
    lowered = entry.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(
            "Entry is missing required notes: " + ", ".join(missing)
        )


def output_directory():
    """Return the directory that should receive ``entry.txt``.

    The grader normally expects ``/output``.  For local runs and
    tests, ``MAKEFUN_OUTPUT_DIR`` can point somewhere safer.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def write_entry():
    """Validate the recipe and write it as UTF-8 without a final newline."""
    validate_entry(ENTRY)

    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)

    destination = directory / "entry.txt"

    # newline="" prevents platform newline translation, preserving the
    # exact character count and the absence of a trailing newline.
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    return destination


def main():
    """Run the entry writer and print a short confirmation."""
    destination = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {destination}")


if __name__ == "__main__":
    main()
