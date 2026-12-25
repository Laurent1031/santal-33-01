import os

RECIPE = """Santal 33 at the Kitchen Table (100 g batch)
You need a 0.1 g scale, a clean glass bottle, and:
Perfumer's alcohol 82.0 g
Sandalwood fragrance oil 6.0 g
Cedarwood oil 3.0 g
Iris (orris) fragrance oil 2.5 g
Ambroxan 2.0 g
Violet fragrance oil 1.5 g
Leather fragrance oil 1.5 g
Papyrus (cypriol) oil 1.0 g
Cardamom oil 0.5 g
Total: 100.0 g. Sandalwood leads, iris softens it, leather and ambrox add the dry warm bite, cardamom is a spark on top.
1. Put ambroxan in the bottle with about 20 g of the alcohol; swirl until dissolved.
2. Weigh in sandalwood, cedar, iris, violet, leather, papyrus and cardamom. Swirl 1 minute.
3. Add the rest of the alcohol, cap, and shake gently 30 seconds.
4. Macerate in a dark cupboard 14 days, shaking briefly daily; harsh at first, it rounds out as it cures. Rest 2 more days.
Patch test first: dab a drop on your inner elbow, wait 24 hours, and use it more widely only if there is no redness or itching. Keep from eyes and flames; stop if skin reacts."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
