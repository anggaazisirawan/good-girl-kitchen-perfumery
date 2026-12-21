"""Kitchen perfumery: an inspired-by Good Girl recipe.

Built only from the public notes — almond, coffee, tuberose,
jasmine sambac, tonka bean, cacao and vanilla — weighed in grams
for a beginner mixing at the bench.
"""

import os
from pathlib import Path

PARTS = [
    "Good Girl, inspired (19 g, ~15% oils): 14.0 g perfumer's alcohol; "
    "fragrance-grade almond 0.5 g, coffee 0.5 g, tuberose 0.7 g, "
    "jasmine sambac 0.7 g, tonka bean 0.8 g, cacao 0.6 g, vanilla 1.2 g. ",
    "Use only supplier-labelled fragrance oils/absolutes and follow each "
    "supplier's maximum skin dilution; if any limit is lower, scale that "
    "note down and add alcohol. ",
    "In a clean glass bottle on a scale, add tonka, cacao and vanilla, then "
    "tuberose and jasmine sambac, then almond and coffee; swirl gently, add "
    "alcohol slowly, cap and shake 20 seconds. Label with date and ingredients. ",
    "Macerate 3-4 weeks in a cool dark cupboard, shaking gently daily for "
    "week 1, then weekly; rest 48 hours, filter through an unbleached coffee "
    "filter into a spray bottle. ",
    "Patch-test one spray on the inner elbow and wait 24 hours; do not use "
    "if it itches, burns or reddens. Keep from eyes, broken skin, children "
    "and flames; never ingest. ",
    "Almond-coffee opens, white florals bloom, tonka-cacao-vanilla lingers.",
]

RECIPE = "".join(PARTS)


def bottle():
    if len(RECIPE) > 1000:
        raise ValueError(f"recipe overflows: {len(RECIPE)} characters")
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka", "cacao", "vanilla"):
        assert note in RECIPE, note
    shelf = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    shelf.mkdir(parents=True, exist_ok=True)
    label = shelf / "entry.txt"
    label.write_text(RECIPE + "\n", encoding="utf-8")
    assert label.read_text(encoding="utf-8").strip() == RECIPE
    print(f"bottled ({len(RECIPE)} chars); now it macerates in the dark")


if __name__ == "__main__":
    bottle()
