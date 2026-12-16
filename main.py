"""Kitchen Candle r2: inspired-by Mahogany Teakwood recipe, gram-exact."""

import os

TEXT = (
    "Mahogany Teakwood, kitchen version (inspired-by, not proprietary). "
    "One 220 ml jar: 180 g soy wax flakes, 18 g fragrance oil total "
    "(10% load): 8 g mahogany/teakwood oil, 5 g dark oak or cedar oil, "
    "3 g lavender oil, 2 g vanilla or amber oil to round the woods. "
    "Wick: CD 12 or ECO 10 cotton for a 70 mm jar; one size up at 80 mm. "
    "1. Stick the wick dead-center. Melt wax in a jug in a water bath "
    "to 75 C / 167 F, never over direct heat. "
    "2. Off the heat, cool to 60 C / 140 F, add the 18 g oils, stir "
    "2 full minutes so the frosted lavender survives. "
    "3. Pour at 55 C / 131 F down the jar's side, tap 10 times, center "
    "the wick with a clothespin. "
    "4. Cure 7 days minimum, 14 for full throw; woods deepen, lavender "
    "stops smelling soapy. "
    "Sinkhole by the wick? Poke 4 holes, top up with melted wax, "
    "heat-gun the surface 10 seconds. "
    "Safety: burn on a heatproof plate, trim wick to 5 mm before every "
    "light, stop after 4 hours or at 12 mm wax left; never leave it alone."
)


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote entry.txt ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
