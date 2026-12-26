# Santal 33 at the Kitchen Table: a beginner recipe, written to the gate file.
# Gate: UTF-8 text, 1 to 1000 characters.
import os

ENTRY = """Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe
No lab needed—just a clean kitchen table, a 0.1 g digital scale, droppers, and a glass bottle.

100 g Batch:
- 85.0 g perfumer's alcohol (190-proof)
- 5.0 g sandalwood oil
- 3.5 g cedarwood oil
- 3.0 g ambrox (10% dilution)
- 0.9 g iris (10% dilution)
- 0.8 g cardamom oil
- 0.6 g papyrus oil
- 0.6 g leather accord
- 0.6 g violet leaf (10% dilution)

Steps
Step 1: Tare your clean bottle and weigh in the oils and accords first; 10% dilutions make potent violet, iris, and ambrox easy to measure.
Step 2: Add the perfumer's alcohol to reach 100.0 g, cap tightly, and swirl gently for 60 seconds.
Step 3: Label the bottle and mature it in a cool, dark cupboard for 4 weeks so the smoky, spicy woods blend smoothly.

Safety: Patch test one drop on your inner forearm and wait 24–48 hours before regular wear. Stop if irritation occurs. Flammable; keep away from eyes and heat."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
