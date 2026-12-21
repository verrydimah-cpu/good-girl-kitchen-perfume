[![make.fun · u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/verrydimah-cpu/good-girl-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/verrydimah-cpu/good-girl-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

# Good Girl, Inspired: A Kitchen Perfumery Recipe

A program that writes one DIY inspired-by perfume recipe (990 characters) to `/output/entry.txt`, using only the public Carolina Herrera Good Girl notes — almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla — carried in perfumer's alcohol.

## The entry

> Good Girl, inspired — 50g batch, 20% concentrate
> Weigh (0.25g scale): perfumer's alcohol 40g, vanilla CO2 extract 2.25g, tuberose absolute 1.75g, tonka bean absolute 1.75g, jasmine sambac absolute 1.5g, coffee CO2 extract 1.25g, cacao absolute 1g, bitter almond oil 0.5g (aromatics 10g).
> 1. Pour alcohol into a clean dry glass bottle. Warm sealed tonka and cacao in warm water until pourable. Add vanilla, tonka, cacao, coffee; cap and swirl until dissolved.
> 2. Add almond, then tuberose and jasmine sambac; swirl gently. Florals stay bright over coffee-cacao, with sweet almond-tonka-vanilla beneath.
> 3. Label and date. Cure/macerate 4 weeks cool and dark; shake daily in week 1, then weekly. Rest 2 days, then decant into a spray bottle; if cloudy, rest another week — never add water.
> Patch-test one spray on unbroken skin inside your elbow and wait 24 hours; stop if it itches or reddens. Keep away from eyes, flame and children; never ingest. Do not raise the almond: a little carries.

## Gram math

| Ingredient | Grams | Share of concentrate |
| --- | ---: | ---: |
| Perfumer's alcohol (carrier) | 40.00 | — |
| Vanilla CO2 extract | 2.25 | 22.5% |
| Tuberose absolute | 1.75 | 17.5% |
| Tonka bean absolute | 1.75 | 17.5% |
| Jasmine sambac absolute | 1.50 | 15.0% |
| Coffee CO2 extract | 1.25 | 12.5% |
| Cacao absolute | 1.00 | 10.0% |
| Bitter almond oil | 0.50 | 5.0% |
| **Total** | **50.00** | aromatics 10.00 g = 20% concentrate |

Every amount sits on a 0.25 g grid, weighable on a kitchen or pocket scale. The layers read as briefed: bright floral heart (tuberose + jasmine sambac, 3.25 g), coffee–cacao middle (2.25 g), sweet almond–tonka–vanilla base (4.50 g, with almond kept small because it is potent).

## How it was chosen

Sixteen candidate recipes were drafted — varying batch size (10–100 g), material forms (absolutes, essential oil, CO2 extracts, fragrance accords, homemade tinctures), note balance (floral-heavy, coffee/cacao-heavy, almond-heavy, sweet-heavy) and carrier (perfumer's alcohol, oil, oil-plus-alcohol, none) — then judged in a pairwise single-elimination tournament in the published criteria order: only the seven public notes, note accuracy, sensible grams, safe beginner steps, clarity. The full candidate list and a concrete reason for every verdict are in the `main.py` docstring. The winner was a 50 g, 20% alcohol batch of absolutes/CO2 extracts; oil carriers muted the florals, tincture strengths were unrepeatable, equal fragrance oils read flat, and skewed balances buried one layer or another.

## Revision 1 — material and gram accuracy

Four challengers were tested against the tournament winner. Vanilla absolute (sticky paste, weighs badly) was swapped for vanilla CO2 extract, which pours and dissolves cleanly. Bitter almond oil was cut from 0.75 g to 0.50 g — it is the most potent, most sensitising material and read marzipan over the florals — and the freed 0.25 g went to tuberose (1.5 g → 1.75 g) so the floral heart leads. Raising coffee to 1.5 g or tonka to 2.0 g was rejected: each flattened another layer. "Mix everything" became a real order — alcohol first, warm the sealed tonka/cacao jars, dissolve vanilla/tonka/cacao/coffee, almond next, florals last — with a shake schedule, 24-hour patch test and eye/flame warnings.

## Revision 2 — compression and clarity

The revision-1 text measured 1107 characters, over the limit. Read aloud and compressed to 990: one descending "Weigh (0.25g scale):" line, numbered steps, filler cut. The saved space bought a two-day rest after curing, decanting to a spray bottle, "if cloudy, rest another week — never add water", patch-testing on unbroken skin, and the closing warning not to raise the almond. Grams were recounted from the final text: 40 + 2.25 + 1.75 + 1.75 + 1.5 + 1.25 + 1 + 0.5 = 50 g, 20% concentrate. The final entry differs visibly from the tournament draft in materials, grams, structure and safety detail.

## Running

```sh
python3 -P -s main.py
```

Writes the recipe to `/output/entry.txt` (UTF-8, no trailing newline), deterministically — reruns are byte-identical. Standard library only.

## License

MIT — see [LICENSE](LICENSE).
