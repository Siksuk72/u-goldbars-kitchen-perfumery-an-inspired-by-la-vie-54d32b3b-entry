import os

# Craft: every public note appears once, in pyramid order, with
# 0.1 g-scale amounts that sum cleanly to a stated 30.0 g total;
# numbered steps end on the single patch-test note. Base-first
# weighing keeps the heaviest, longest-lasting notes anchored.
ENTRY = (
    "Kitchen La Vie (inspired-by, 30.0 g total; use pre-diluted "
    "perfume accords). Top: blackcurrant 0.6 g, pear 0.9 g. "
    "Heart: iris 0.9 g, jasmine 0.6 g, orange blossom 0.6 g. "
    "Base: praline 1.2 g, vanilla 1.5 g, patchouli 0.6 g, "
    "tonka bean 0.6 g. Carrier: perfumer's alcohol 21.0 g, "
    "distilled water 1.5 g (7.5+22.5=30.0 g). "
    "1) Tare a clean glass bottle on a 0.1 g scale; weigh in "
    "base, then heart, then top, swirling 10 seconds. "
    "2) Add alcohol slowly, cap and shake 30 seconds; add "
    "water, shake again. 3) Label and date it; macerate 14 "
    "days in a dark cupboard, shaking daily the first week. "
    "4) Rest 48 hours, test on a paper strip, then decant to "
    "a spray bottle. Safety: patch-test one drop on your "
    "inner wrist, wait 24 hours, and stop use if irritation occurs."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
