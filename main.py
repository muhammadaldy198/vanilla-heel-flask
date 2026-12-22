import os

ENTRY = """Vanilla Heel - a 50g bottle, 20% eau de parfum, sweet base loudest.
Weigh into a clean dry glass bottle: almond 2g, tonka bean 2g, vanilla 2g, tuberose 1g, jasmine sambac 1g, coffee 1g, cacao 1g. Sweet almond-tonka-vanilla base (6g) carries the drydown; bright tuberose-jasmine heart (2g) lifts it; coffee-cacao middle (2g) keeps it dark, never candy-sweet. Add perfumer's alcohol 40g last. Total 50g; oils 10g = 20%.
Mix: cap and roll gently for 1 minute; do not shake hard. Rest 48 hours in a cool dark cupboard, then roll once a day. Cure 28 days in total before wearing; maceration melts the base into one warm almond-vanilla trail.
QC on a paper strip on days 7, 14 and 28. If sweetness cloys, cure 7 more days; if flowers vanish, next batch move 1g from vanilla to tuberose; if coffee bites, move 1g from coffee to almond. Never add drops by eye.
Safety: keep away from flame and eyes. Patch-test one spray on the inner forearm, wait 24 hours, stop if redness or itching starts. Label date and ingredients.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
