"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Writes exactly three short steps, in English, to rescue the edible top
layer of a pot of freshly cooked rice whose bottom has scorched.
The gate wants UTF-8 text of 1 to 280 characters in /output/entry.txt.
"""

import os
import sys

STEPS = [
    "Off the heat, lid on: rest a minute so the scorch stops creeping.",
    "Spoon the top layer into a warm bowl, never stirring, stopping a finger above the dark crust.",
    "Drape a damp towel over the bowl 5 minutes to lift the smoke; pick out dark grains, fluff with a fork.",
]


def build_text():
    return " ".join(f"{i}. {step}" for i, step in enumerate(STEPS, 1))


def check_gate(text):
    """Mirror the sealed gate: UTF-8, 1-280 chars, exactly three steps."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-280")
    for marker in ("1. ", "2. ", "3. "):
        if text.count(marker) != 1:
            raise ValueError(f"expected exactly one '{marker}' step marker")
    if "4. " in text:
        raise ValueError("entry must hold exactly three steps")
    text.encode("utf-8")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.txt")


def main():
    text = build_text()
    check_gate(text)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
