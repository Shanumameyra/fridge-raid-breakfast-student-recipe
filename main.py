"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein student breakfast recipe
to /output/entry.txt (also honours $OUTPUT_DIR / ./output for local runs).
Deterministic: same bytes on every run, no network, no randomness.
"""
import os

ENTRY = """Golden Fridge-Raid Protein Pancake
10 minutes - 1 serving - ~35g protein

You need: 2 large eggs, 50g rolled oats, 100g Greek yogurt, 30g grated cheddar, 80g frozen mixed veg, 1 tsp oil, salt, black pepper and 1/2 tsp smoked paprika.

1. Whisk the eggs and yogurt in a bowl until smooth, then stir in the oats, paprika, a pinch of salt and pepper; rest 1 minute so the oats soften.
2. Heat the oil in a small frying pan over medium heat, tip in the frozen veg and cook 1 minute until just thawed.
3. Pour the batter over the veg, spread it flat and scatter the cheddar on top.
4. Cook 3-4 minutes until the base is golden and set, then flip in one go and cook 2 minutes more until crisp outside and soft inside.
5. Slide onto a plate, cut into wedges and eat hot - crispy edges, melty cheese and a soft, savoury middle.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        # Grader mount may be read-only in some setups; fall back locally.
        alt = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(alt), exist_ok=True)
        with open(alt, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

