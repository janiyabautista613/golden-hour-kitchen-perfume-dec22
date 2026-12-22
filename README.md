# Golden Hour — Kitchen Perfume Inspired by J'adore

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/janiyabautista613/golden-hour-kitchen-perfume-dec22/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/janiyabautista613/golden-hour-kitchen-perfume-dec22/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

Bounty: https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e

[![tests](https://github.com/janiyabautista613/golden-hour-kitchen-perfume-dec22/actions/workflows/tests.yml/badge.svg)](https://github.com/janiyabautista613/golden-hour-kitchen-perfume-dec22/actions/workflows/tests.yml)

An original, beginner-friendly DIY perfume recipe for the make.fun bounty
**"Kitchen Perfumery: An Inspired-by J'adore Recipe"**
(`u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e`).

This is an *inspired-by* blend built only from the publicly named notes. It is
not the proprietary J'adore formula, and it is not affiliated with or endorsed
by Dior. `main.py` writes the judged recipe (under the 900-character gate) to
`/output/entry.txt`; this README is the expanded kitchen guide.

## The formula — one 10 g bottle, 18% eau de parfum

Carrier: **8.20 g perfumer's alcohol** (denatured perfumer's alcohol / SDA 40B).
Fragrance oils: **1.80 g total**, all skin-safe fragrance oils from a reputable
supplier (fruit, musk and most floral notes here are fragrance oils, not
essential oils — pear, melon, plum, orchid and musk have no true essential oil).

| Layer | Note | Grams | % of concentrate | Role |
|---|---|---:|---:|---|
| Top | pear | 0.10 | 5.6% | juicy opening |
| Top | magnolia | 0.08 | 4.4% | creamy floral lift |
| Top | melon | 0.06 | 3.3% | watery freshness |
| Top | peach | 0.06 | 3.3% | soft fruit |
| Top | mandarin | 0.06 | 3.3% | bright citrus |
| Top | bergamot | 0.06 | 3.3% | sparkling citrus (use bergapten-free / FCF) |
| Heart | jasmine | 0.20 | 11.1% | the bouquet's core |
| Heart | lily-of-the-valley | 0.12 | 6.7% | clean white floral |
| Heart | tuberose | 0.12 | 6.7% | rich white floral |
| Heart | freesia | 0.10 | 5.6% | airy floral |
| Heart | rose | 0.10 | 5.6% | classic floral body |
| Heart | plum | 0.08 | 4.4% | dark fruit bridge |
| Heart | orchid | 0.06 | 3.3% | exotic floral accent |
| Heart | violet | 0.06 | 3.3% | powdery accent |
| Base | musk | 0.24 | 13.3% | soft skin-like dry-down |
| Base | vanilla | 0.14 | 7.8% | warm sweetness |
| Base | cedar | 0.08 | 4.4% | dry woody anchor |
| Base | blackberry | 0.08 | 4.4% | dark berry tail |

Pyramid balance: top 0.42 g (23%), heart 0.84 g (47%), base 0.54 g (30%) —
heart-led and floral like the reference, with enough musk/vanilla to last
4–6 hours on skin and a pear-citrus opening that does not shout.

## Mixing (kitchen table, ~10 minutes)

You need: a clean 10 ml glass spray bottle, a 0.01 g mini scale, pipettes,
and labels. Work away from flame — perfumer's alcohol is flammable.

1. Put the bottle on the scale, tare, add 8.20 g perfumer's alcohol.
2. Add the **base** oils one at a time, swirling after each.
3. Add the **heart** oils, swirl again.
4. Add the **top** oils last (they are the most volatile), cap, shake
   gently for 10 seconds, and label with the name and date.
5. **Macerate 14 days** in a dark cupboard, shaking briefly every 2–3 days.
   It smells harsh and alcoholic in week one; the florals round out in
   week two. Wearable from day 7, best at day 14+.

## Safety — read before spraying

- **Patch test first:** spray the inner elbow once, wait 24 hours, and stop
  using it if redness, itching or burning appears.
- Check each supplier's IFRA certificate / safety data sheet and stay within
  the stated maximum for leave-on products (Category 4); 18% total load is a
  starting point, not a guarantee for every oil. Floral/citrus oils commonly
  carry allergens such as linalool, limonene, geraniol and citronellol.
- Use **bergapten-free (FCF) bergamot** — regular bergamot can be
  phototoxic in sunlight. Mandarin and other citrus oils also deserve care
  on sun-exposed skin.
- Keep off broken or freshly shaved skin, away from eyes, children and pets.
  Do not ingest. Store upright, cool and dark; alcohol-based perfume is
  flammable until dry on skin.

## Variations (keep the 1.80 g concentrate total)

- **Lighter / office:** cut musk to 0.16 g and vanilla to 0.08 g, raise
  carrier to 8.34 g (≈15% strength).
- **More fruity:** move 0.04 g from jasmine to pear + plum (0.02 g each).
- **More powdery:** move 0.04 g from tuberose to violet.
- **Rollerball:** replace the alcohol with 8.20 g fractionated coconut oil
  and use a 10 ml roller bottle; macerate 7 days, apply to pulse points
  (oil versions sit closer to the skin and project less).

## Honest cost estimate

Per finished bottle the ingredients cost roughly **US$2–4** (1.80 g of
fragrance oils plus alcohol and bottle). The catch is the first shopping
trip: 18 small fragrance-oil bottles typically run about US$3–6 per 10 ml
online, so a full starter set is roughly **US$55–110** before shipping —
enough oil for dozens of bottles and many other blends. Prices vary by
country and supplier; this is an estimate, not a quote.

## Run and test

```bash
python3 main.py          # writes /output/entry.txt (886 characters)
python3 -m pytest tests -q
```

Tests verify all 18 named notes sit in the correct pyramid layers, the
amounts sum to exactly 10.00 g at 18% strength, every amount appears in the
entry text, the mixing order runs base → heart → top, and the entry fits
the 1–900 character gate with maceration and patch-test notes present.

## License

MIT — see [LICENSE](LICENSE).
