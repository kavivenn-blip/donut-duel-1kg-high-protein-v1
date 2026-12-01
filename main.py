"""Donut Duel: The 1 kg High-Protein Recipe (make.fun entry v1).

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Deterministic: the text is a constant, so every run writes identical bytes.
No network, no dependencies beyond the Python standard library, no
environment secrets, no timestamps.
"""

import os

# The recipe, written by this session's builder for the bounty judge.
# 934 code points: inside the gate (1-1000) and the working range (700-1000).
RECIPE = (
    "THE THERMOMETER IS THE RECIPE \u2014 1 KG DONUTS (24)\n"
    "1000g high-protein flour, 15g instant yeast, 120g sugar, 15g salt, "
    "450ml warm milk, 2 eggs, 80g soft butter. Mix, knead 10 min until "
    "smooth and stretchy, rise 60-90 min until doubled. Roll 1.5cm, cut 24 "
    "rings, proof 30-45 min. Fry at exactly 175C, 60-90 seconds a side, "
    "until golden brown. Drain on a wire rack. That number is the whole "
    "recipe: at 175C the crust seals in a minute and the inside stays soft; "
    "at 160C the donut drinks oil; at 190C it burns outside and stays raw "
    "inside.\n"
    "TOPPINGS: Vanilla glaze (200g icing sugar, 3 tbsp milk, vanilla) or "
    "chocolate glaze (150g dark chocolate + 50ml cream).\n"
    "TIPS: Clip a thermometer to the pot and adjust the heat between "
    "batches. Poke-test the proof \u2014 slow spring-back, fry now. Fry four "
    "at a time; a crowded pot drops the oil temperature and greases every "
    "ring. Eat one warm: the crust crackles and the middle stays soft till "
    "tomorrow.\n"
)

# Gate: /output/entry.txt must hold 1-1000 characters of UTF-8 text.
# Both bounds are checked at runtime so a bad edit fails loudly instead
# of shipping an entry the gate would refuse.
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    if not MIN_CHARS <= len(RECIPE) <= MAX_CHARS:
        raise SystemExit(f"recipe is {len(RECIPE)} characters, outside 1-1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created_dir = not os.path.exists(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if created_dir:
        # Gate G15: output folder readable by everyone.
        os.chmod(out_dir, 0o755)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
