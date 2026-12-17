import os

TEXT = """Mahogany Teakwood, kitchen version (my blend from its public notes)

One 200 ml jar, one scale: 170 g soy wax, 17 g fragrance oils (10% load), one CD-12 wick for a 7.5 cm jar.

Weigh the 17 g note by note: 7 g rich mahogany and 5 g black teakwood carry the warm woody body, 3 g dark oak dries it down so it never turns sweet, 2 g frosted lavender sits on top, the cool first sniff before the woods take over. Lavender leads, mahogany stays.

1. Stick the wick dead centre, clip it straight.
2. Melt the wax in a jug standing in simmering water, to 80 C and no hotter.
3. Off the heat at 65 C, stir in all 17 g for a full 2 minutes. Hotter cooks the lavender off.
4. Pour slowly at 57 C down the jug wall, not onto the wick. Keep a spoonful back.
5. Cool untouched 6 hours. Sinkhole by the wick? Melt the spoonful, top up.
6. Cure 14 days before the first burn. The woods round out in week two.

Safety: trim the wick to 5 mm before every burn, 4 hours max, never lit in an empty room.
"""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
