import os

LINES = [
    "La Vie, Kitchen Batch - 30.0 g, inspired by La Vie Est Belle",
    "Use perfume-grade fragrance oils/accords, not food flavouring.",
    "Tare a glass bottle on a 0.1 g scale; add base first: praline accord 0.7 g, vanilla 0.5 g, tonka bean 0.3 g, patchouli 0.2 g.",
    "Add the heart: jasmine 0.5 g, iris 0.4 g, orange blossom 0.4 g; then the top: pear 0.6 g, blackcurrant 0.4 g.",
    "Pour in perfumer's alcohol 26.0 g (30.0 g total), cap, and shake 30 seconds until clear.",
    "Label, then macerate capped in a dark cupboard 14 days, shaking gently daily week one; rest 2 days.",
    "Pear-blackcurrant sparkle settles over iris, jasmine and orange blossom into warm praline, vanilla and tonka, patchouli whispering beneath.",
    "Patch test first: dab inside the elbow, wait 24 hours, and skip it if redness or itching appears.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = "\n".join(LINES) + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
