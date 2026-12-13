import os

LINE = (
    "Formula: \"Studio product photo of [PRODUCT] in [COLOR/FINISH], centered on "
    "[BACKGROUND: seamless matte pastel / marble / linen], soft key light from upper "
    "left, gentle shadow lower right, 45-degree three-quarter angle, 85mm lens, f/8, "
    "crisp label detail, subtle reflection, premium e-commerce style, no hands, no "
    "text, square crop.\" Example: \"Studio product photo of a matte black ceramic "
    "mug, centered on seamless warm beige, soft key light upper left, 45-degree angle, "
    "85mm, f/8, crisp glaze detail, subtle reflection, premium e-commerce style, no "
    "hands, no text, square crop.\""
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
print(len(LINE.split()), "words")
