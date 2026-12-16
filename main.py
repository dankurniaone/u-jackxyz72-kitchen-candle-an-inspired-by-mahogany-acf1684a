import os

ENTRY = """Mahogany Teakwood, kitchen version. My own blend from the public notes.

One 220 ml jar, 198 g filled: 180 g soy container wax, 18 g fragrance oil (10% of wax weight), CD-12 wick for a 75 mm jar. Plus scale and thermometer.
Blend: 7 g rich mahogany, 6 g black teakwood, 3.5 g dark oak, 1.5 g frosted lavender. Total 18 g. Woods lead; lavender is a cold edge, then steps back.

1. Warm and dry the jar. Stick the wick tab in the centre, wick held straight by a pencil across the rim.
2. Melt the wax in a jug in simmering water to 75C. Stir until clear, off the heat.
3. At 65C add all the fragrance. Stir slowly 2 minutes so it binds instead of pooling.
4. At 57C pour slowly down the jar wall, keeping a spoonful back. Tap once for bubbles. Fill any dip by the wick with that spoonful, remelted.
5. Lid after 24 hours. Cure 10 days before lighting; soy lit early throws thin.

Safety: trim the wick to 5 mm before every burn, or it mushrooms and soots the glass.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
