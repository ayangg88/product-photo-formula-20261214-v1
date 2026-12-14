"""Reusable AI image prompt formula for studio e-commerce product photos.

Only the bracketed slots change between products; every other word stays
locked so lighting, angle, lens, backdrop, and style match across a range.
"""

import os

TEXT = """TEMPLATE: Studio product photo of [PRODUCT], [FINISH], centered hero, 45° three-quarter, eye-level, 85mm f/8 deep focus, seamless matte [BACKGROUND] backdrop, softbox key 45° left, fill card right, rim light behind, 5500K diffused daylight, soft contact shadow, sharp texture, true color, no props/hands/text, photorealistic e-commerce catalog, 1:1.

EXAMPLE: Studio product photo of wireless earbuds case, matte black, centered hero, 45° three-quarter, eye-level, 85mm f/8 deep focus, seamless matte warm beige backdrop, softbox key 45° left, fill card right, rim light behind, 5500K diffused daylight, soft contact shadow, sharp texture, true color, no props/hands/text, photorealistic e-commerce catalog, 1:1.

Swap only [slots]; keep rest locked."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
