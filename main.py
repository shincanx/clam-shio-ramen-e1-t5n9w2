#!/usr/bin/env python3
"""Clam-Liquor Ice Cube Shio -- one line, one bowl, no dilution.

Craft notes for this shio ramen, written while the clams were still shut:

Most ramen lines spend their budget on adjectives. This one spends it
on numbers, because a recipe you cannot cook tonight is just a slogan
with noodles in it, and the brief punishes slogans on sight.
The broth builds itself: clams give up their liquor into plain water,
sake lifts the brine so it reads as sweetness instead of fishiness,
and kombu steeped after the strain adds the quiet glutamate floor
that makes a clear shio taste deep rather than merely salty.
White soy is the tare here, chosen over dark soy because it seasons
without staining a broth whose whole beauty is that it stays pale.
The half teaspoon of salt is not redundant; white soy brings aroma,
salt brings the clean edge, and clam liquor varies enough that the
bowl needs both anchors before the noodles ever go in.
Two minutes for the noodles is a promise about texture: shio broth
is light, so the noodle has to arrive with its bite intact, not
swollen from sitting in hot soup while someone finds the chopsticks.
Lemon on top is the bright note, a small acid spark against all that
ocean, the same reason a wedge sits beside grilled shellfish.
Then the trick, the part worth remembering tomorrow: one cube of
frozen clam liquor, dropped in at serving instead of plain ice.
Ordinary ice would cool and dilute the bowl as it melted, undoing
the seasoning minute by minute. A clam-liquor cube melts the other
way, returning concentrated brine to the broth exactly as the
noodles start drinking it up, so the last spoonful tastes more
oceanic than the first instead of weaker.
That reversal -- a bowl that deepens while you eat it -- is the
whole entry in one gesture, and every number before it exists so
the gesture lands on a broth worth deepening.
The line below is that recipe, compressed until it fits one breath
and the two-hundred-character gate, with nothing cookable left out.
"""

import os
from pathlib import Path

# Final line, promoted from the draft variant after the gate check:
# the salt gets its exact half-teaspoon back, wakame steps aside, and
# the closing clause keeps the reversal -- deepens, never weakens --
# that makes the frozen clam-liquor cube worth remembering.
LINE = "Simmer 200g clams in 600ml water+sake 4min, strain, steep kombu 10min, add 1½tbsp white soy+½tsp salt, boil 120g noodles 2min, top clams/lemon, add clam-liquor ice cube: broth deepens, not weakens."


def main() -> None:
    """Write the single final line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
