import os

TEXT = """Citrus-Last Coco (30ml, inspired-by)
Oils (perfume shop): bergamot, Sicilian orange, May rose, jasmine, lychee, patchouli, vetiver, vanilla, white musk; perfumer's alcohol; 30ml spray bottle, 2 shot glasses, dropper.
1) Cup 1 (base+heart): patchouli 6 drops, vetiver 3, vanilla 4, white musk 5, May rose 8, jasmine 6, lychee 6. Stir, rest 30 min - the warm rose-patchouli spine.
2) Cup 2 (top): bergamot 12, Sicilian orange 10, kept apart so citrus sparkle isn't buried.
3) Stir 27ml alcohol into cup 1, add cup 2 last, stir 10 sec, pour into bottle, shake. Rest overnight dark; wear next day, rounder in a week.
Strip-test, wait 15 min: too sharp +2 vanilla, too sweet +3 bergamot, flat +2 lychee.
Patch-test inner elbow 24h; not on broken/irritated skin. Flammable; store cool/dark, from flame.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
