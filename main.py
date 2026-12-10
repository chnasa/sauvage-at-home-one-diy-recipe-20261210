"""Sauvage-Inspired DIY: 30 g, 15% EDP, Weighed in Grams.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/recipe.md (fallback ./output/recipe.md)
and prints the exact same recipe to stdout. Standard library only, fully
deterministic: no clock, no random, no network, no unordered iteration.
"""

import os

RECIPE = """# Sauvage-Inspired DIY: 30 g, 15% EDP, Weighed in Grams

An original inspired-by formula for a fresh, spicy-woody eau de parfum in the
spirit of Dior Sauvage. This is NOT the commercial Dior formula — it is a
home-blender recipe built from the public notes (Calabrian bergamot, Sichuan
pepper, lavender, star anise, ambroxan, vanilla) and weighed in grams so every
batch is reproducible.

## Batch at a glance

- Batch size: 30.00 g of finished perfume
- Final concentration: 15.0% EDP (eau de parfum)
- Aromatic concentrate: 4.50 g
- Perfumer's alcohol 96%: 25.50 g
- Check: 4.50 g + 25.50 g = 30.00 g, and 4.50 / 30.00 = 15.0% exactly.

## What you need

- Digital scale accurate to 0.01 g (weigh everything — no drops, no "to taste")
- Small amber glass bottle with a tight cap (for the concentrate)
- 30 ml amber glass spray bottle (for the finished perfume)
- Glass stirring rod or clean stainless-steel spatula
- Coffee filter paper and a small funnel (for chill-filtering)
- Perfumer's alcohol 96% (25.50 g)
- The six aromatics below, all weighed in grams

## The concentrate — 4.50 g, 100%

| Aromatic | Role | % of concentrate | Grams |
| --- | --- | --- | --- |
| Calabrian bergamot essential oil, bergaptene-free | TOP | 30% | 1.35 g |
| Lavender essential oil | HEART | 20% | 0.90 g |
| Sichuan pepper essential oil | HEART | 10% | 0.45 g |
| Star anise essential oil | HEART | 10% | 0.45 g |
| Ambroxan (crystals) | BASE | 15% | 0.67 g |
| Vanilla absolute | BASE | 15% | 0.68 g |
| **Total** | | **100%** | **4.50 g** |

Check: 1.35 + 0.90 + 0.45 + 0.45 + 0.67 + 0.68 = 4.50 g.
Note on rounding: 15% of 4.50 g is 0.675 g, so ambroxan is weighed at 0.67 g
and vanilla absolute at 0.68 g — the pair still sums to 1.35 g and the
concentrate total stays exactly 4.50 g.

How the pyramid works: bergamot opens bright and citrus-fresh on top;
lavender, Sichuan pepper and star anise give the spicy-floral heart; ambroxan
and vanilla anchor a warm, woody-amber base that lasts on skin.

## Mixing order — base first

1. Base first: put the ambroxan crystals (0.67 g) and vanilla absolute
   (0.68 g) in the amber bottle. Warm 5.00 g of the perfumer's alcohol first:
   stand the closed alcohol bottle in a bowl of warm water at about 40°C
   for a few minutes — never heat alcohol over a direct flame or on a stove,
   it is highly flammable. Pour the warmed alcohol over the crystals and
   stir until the ambroxan is fully dissolved — no grains left. Let the
   bottle cool back to room temperature before you move on to the heart
   notes. That 5.00 g is part of the 25.50 g of alcohol for the whole batch,
   not extra on top of it. This is the step that makes the base smooth
   instead of gritty.
2. Heart next: add lavender (0.90 g), Sichuan pepper (0.45 g) and star anise
   (0.45 g). Stir for 30 seconds.
3. Top last: add Calabrian bergamot (1.35 g). Stir for 30 seconds. Bergamot
   goes in last because it is the most volatile note — adding it first would
   lose the fresh opening while you handle the rest.
4. Cap tightly and label the bottle with the date and "concentrate — 4.50 g".

## Maceration — 28 days

- Store the capped concentrate bottle in a cool, dark place for 28 days.
- Shake gently once a week (four shakes in total) — do not shake daily, and
  do not open the bottle to smell it during maceration.
- After 28 days, chill-filter: put the bottle in the fridge for 24 hours,
  then filter the cold concentrate through coffee filter paper into a clean
  amber bottle. Discard the filter paper. Any wax or haze stays on the paper;
  the filtered concentrate is clear.

## Dilution — to 15.0% EDP

- Weigh 20.50 g more perfumer's alcohol 96% into the filtered mixture
  (9.50 g: 4.50 g concentrate + 5.00 g alcohol) — the other 5.00 g of
  alcohol went in at mixing step 1 to dissolve the ambroxan. Stir gently
  for 30 seconds.
- Check: 4.50 g concentrate + 5.00 g alcohol (step 1) + 20.50 g alcohol
  (now) = 30.00 g, and 4.50 / 30.00 = 15.0% EDP.
- Rest 48 hours in the capped spray bottle, cool and dark, before first use.
  The two days of rest let the alcohol edge soften and the notes marry.
- Spray once on skin, not on clothes, for the first wear.

## Skin test — pick your strength

- After the 48-hour rest, take 1.00 g of the finished 15% EDP into a small
  labelled vial and add 0.33 g of perfumer's alcohol: 1.00 g + 0.33 g =
  1.33 g of sample at 11.28% (0.15 g concentrate / 1.33 g = 11.28%).
- Spray the 15% once on one forearm and the 11.28% sample once on the
  other, at the same time. Note the hour each side fades, then wear daily
  whichever strength lasted long enough without overpowering — the batch
  recipe itself stays 15.0% EDP either way.

## Safety — read before you start

- Patch test: apply one drop of the finished 15% EDP to the inside of your
  elbow and wait 24 hours. Do not use it if you get redness, itching or a
  rash — stop use at once if irritation appears later.
- Flammable: perfumer's alcohol is highly flammable. Mix in a ventilated
  room, keep the bottle and all materials away from flames, heat and sparks,
  and never smoke while mixing.
- Ventilation: work with the window open or a fan running; do not inhale
  concentrated vapours at close range.
- Phototoxicity: this recipe uses bergaptene-free bergamot oil only. Never
  substitute regular bergamot oil — it can cause sunburn-like skin reactions
  in sunlight.
- Storage: keep the finished perfume in its amber glass bottle, cool and
  dark, tightly capped, out of reach of children and pets.
- Do not spray into eyes, onto broken skin or open wounds. Keep essential
  oils undiluted off skin — they are used here only as part of the 15% EDP.
- If swallowed or in eyes, rinse with water and seek medical advice.

## Why this recipe works

Every number is weighed and every step has a reason: base-first mixing
dissolves the solid ambroxan before the volatiles go in, 28 days of
maceration rounds off the pepper-anise edge, chill-filtering removes haze,
and the 15.0% dilution is a true EDP strength — strong enough to last,
light enough to wear daily. Weigh it, wait for it, patch-test it.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "recipe.md")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
