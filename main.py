import os

TEXT = """Mahogany Teakwood, kitchen version (one 220 ml jar)

Weigh first, in grams:
- 182 g soy-coconut container wax
- 18 g fragrance (9% of the 200 g fill): 7 g mahogany, 5 g black teakwood, 4 g dark oak, 2 g frosted lavender
- 1 CD-12 cotton wick, stuck dead centre of a clean, dry 75 mm jar

Melt: wax in a jug set in simmering water, never direct heat. Off the heat at 75°C, clear and still.
Blend: at 60°C add the four oils, stir slowly 2 full minutes, scraping the walls so nothing pools below.
Pour: at 55°C, slow and low. Tap the sides for bubbles, centre the wick with a clothespin across the rim.
Set: undisturbed 24 hours, then lid and cure 10 days. The woods need the wait; day two only smells lavender.
Sinkhole by the wick? Hairdryer on low, 20 seconds, levels it.
First burn: trim wick to 5 mm, burn till the melt pool reaches the glass (about 2 hours) so it never tunnels.

Safety: never burn unattended, keep off draughty shelves, stop for good at 10 mm of wax left."""

assert 1 <= len(TEXT) <= 1000
assert "  " not in TEXT

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
