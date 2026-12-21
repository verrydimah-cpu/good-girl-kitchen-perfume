#!/usr/bin/env python3
"""Good Girl, inspired: a kitchen perfumery recipe.

Writes one DIY inspired-by perfume recipe (<=1000 characters) to
/output/entry.txt, using only the public Carolina Herrera Good Girl
notes: almond, coffee, tuberose, jasmine sambac, tonka bean, cacao
and vanilla, carried in perfumer's alcohol.

How the recipe was chosen
-------------------------
Sixteen candidate recipes were drafted, varying batch size, material
forms (absolutes, essential oil, CO2 extracts, fragrance accords,
homemade tinctures), note balance and carrier (perfumer's alcohol,
oil, or none). They were judged pairwise, single-elimination, in the
published criteria order: (1) only the seven public notes, (2) note
accuracy -- bright tuberose/jasmine sambac floral heart, coffee and
cacao middle, sweet almond/tonka/vanilla base at believable
strengths, (3) sensible grams that add up to a workable batch and
can be weighed in 0.25 g steps, (4) safe beginner mixing,
maceration/curing and patch-test steps, (5) clarity.

Candidates (aromatics in grams unless stated; carrier last):
 A. 30 g oil roller: each note 0.5 g as fragrance accord, 26.5 g oil.
 B. 50 g alcohol, absolutes/CO2: vanilla 2.25, tonka 1.75, jasmine
    sambac 1.5, tuberose 1.5, coffee 1.25, cacao 1.0, almond 0.75;
    40 g perfumer's alcohol (20% concentrate).
 C. 100 g alcohol: B doubled, 80 g alcohol.
 D. 10 g neat concentrate only, no carrier, B's aromatics.
 E. 50 g alcohol, seven fragrance oils at 1.43 g each, 40 g alcohol.
 F. 50 g homemade tinctures: 7 g each of seven kitchen tinctures,
    1 g alcohol top-up; strengths unknown.
 G. 50 g floral-heavy: tuberose 3.0, jasmine sambac 3.0, coffee 0.5,
    cacao 0.5, almond 0.5, tonka 1.0, vanilla 1.5; 40 g alcohol.
 H. 50 g coffee/cacao-heavy: coffee 3.0, cacao 2.5, tuberose 1.0,
    jasmine sambac 1.0, almond 0.5, tonka 1.0, vanilla 1.0; 40 g alc.
 I. 50 g almond-heavy: almond 2.0, tuberose 1.5, jasmine sambac 1.5,
    coffee 1.0, cacao 0.75, tonka 1.5, vanilla 1.75; 40 g alcohol.
 J. 50 g sweet-heavy: vanilla 3.5, tonka 3.0, almond 0.5, tuberose
    1.0, jasmine sambac 1.0, coffee 0.5, cacao 0.5; 40 g alcohol.
 K. 25 g alcohol mini: B halved (almond 0.375 g), 20 g alcohol.
 L. 50 g weak spray: B's aromatics halved to 5 g, 45 g alcohol (10%).
 M. 50 g extrait: B's aromatics x1.5 to 15 g, 35 g alcohol (30%).
 N. 50 g oil-plus-alcohol: B's aromatics, 20 g oil + 20 g alcohol.
 O. 50 g absolutes listed with no total and no concentrate percent.
 P. 50 g like B but cured only 48 hours before wearing.

Tournament (single elimination, concrete reason per verdict):
Round of 16:
 A vs B -> B: oil mutes the bright florals and coffee; alcohol
   carries the heart and middle as described (criterion 2).
 C vs D -> C: neat concentrate is far too strong to wear safely;
   a diluted batch wins on safety (4), despite C's size.
 E vs F -> E: equal fragrance oils are flat, but tincture strengths
   are unknowable, so E's grams are at least repeatable (3).
 G vs H -> G: floral-heavy keeps a recognisable bright heart;
   coffee/cacao-heavy buries it under bitterness (2).
 I vs J -> J: 2 g almond turns marzipan-like and raises skin-load
   concerns; sweet-heavy is cloying but safer (2, then 4).
 K vs L -> L: halving B forces 0.375 g almond, off the 0.25 g grid;
   L stays weighable, if weak (3).
 M vs N -> M: oil and alcohol separate in the bottle; a single
   carrier stays mixed and clear to follow (3, 5).
 O vs P -> P: P states a total and percent; O leaves the beginner
   unable to check the batch adds up (3). P's short cure is noted.
Quarter-finals:
 B vs C -> B: same balance, but 50 g is a kitchen-sized, affordable
   first batch; 100 g wastes costly absolutes if it disappoints (3).
 E vs G -> G: real absolutes at unequal, character-led strengths
   beat seven equal fragrance oils for note accuracy (2).
 J vs L -> J: J at least reads sweet and warm like the base;
   L at 10% with halved florals reads thin and fleeting (2).
 M vs P -> P: 30% extrait is harsh and costly for a beginner;
   P's 20% strength is wearable, cure aside (2, 4).
Semi-finals:
 B vs G -> B: G's 6 g of florals turns soapy and pushes coffee and
   cacao out of the middle; B keeps all three layers in proportion.
 J vs P -> P: J's 7 g sweet base smothers heart and middle alike;
   P keeps florals, coffee-cacao and base each audible (2).
Final:
 B vs P -> B: identical formula, but B cures four weeks with a
   patch test; P's 48-hour cure would smell harsh and unfinished,
   so B wins on safe, complete beginner steps (4).

Tournament winner draft (candidate B, before revisions):
  "Good Girl, inspired perfume, 50 grams total. Ingredients:
   perfumer's alcohol 40g, vanilla absolute 2.25g, tonka bean
   absolute 1.75g, jasmine sambac absolute 1.5g, tuberose absolute
   1.5g, coffee CO2 extract 1.25g, cacao absolute 1g, bitter almond
   essential oil 0.75g. Mix everything in a glass bottle, shake,
   leave four weeks in the dark, shake now and then, then patch
   test on your arm before wearing it properly."

Revision 1 -- material and gram accuracy challengers:
Four challengers were tested against the winner draft on criteria
2-4. (a) Vanilla absolute (a sticky paste that clings to the jar and
weighs badly) vs vanilla CO2 extract: CO2 adopted -- it pours,
dissolves in alcohol, and a beginner can weigh 2.25 g cleanly.
(b) Almond 0.75 g vs 0.50 g: bitter almond oil is the most potent,
most sensitising material here, and at 0.75 g it reads marzipan over
the florals; 0.50 g adopted, and the freed 0.25 g moved to tuberose
(1.5 g -> 1.75 g) so the bright floral heart leads jasmine sambac
(1.5 g) instead of trailing the base. (c) Coffee 1.25 g -> 1.5 g
funded from vanilla: rejected -- coffee would shout over cacao and
the heart, flattening the middle. (d) Tonka 1.75 g -> 2.0 g funded
from jasmine sambac: rejected -- the base turns cloying and the
heart dims. Revision 1 also replaced "mix everything" with a real
order (alcohol first; warm the sealed tonka/cacao jars in warm water
until pourable; dissolve vanilla/tonka/cacao/coffee; almond next;
florals last), stated 20% concentrate and 10 g aromatics, added a
shake schedule, a 24-hour patch test, and eye/flame warnings. The
gram sum was rechecked: 40 + 2.25 + 1.75 + 1.75 + 1.5 + 1.25 + 1.0
+ 0.5 = 50.0 g, every amount on the 0.25 g grid.

Revision 2 -- compression and clarity read-aloud:
The revision-1 text measured 1107 characters, over the 1000 limit,
so it was read aloud and compressed without losing any judged
element: the ingredient list became one "Weigh (0.25g scale):" line
in descending order, steps were numbered 1-3, "20 percent" became
"20%", and filler ("you will need", "which makes", "put the cap on
and") was cut. Two safety/clarity gains were bought with the saved
space: "never ingest" was kept beside eyes/flame/children, and a
closing "Do not raise the almond: a little carries" warns beginners
off the likeliest dosing error. A two-day rest after curing was
added so the first spray is not judged straight off a shake, plus
decanting to a spray bottle, "if cloudy, rest another week -- never
add water", and patch-testing on unbroken skin specifically. The
grams were then recounted from the final text itself -- 40 + 2.25 +
1.75 + 1.75 + 1.5 + 1.25 + 1 + 0.5 = 50 g, aromatics 10 g, 20%
concentrate -- and the final text differs visibly from the
tournament winner draft in materials (vanilla CO2, not absolute),
grams (almond 0.5 g, tuberose 1.75 g), structure and safety detail.
"""

import os

ENTRY = (
    "Good Girl, inspired — 50g batch, 20% concentrate\n"
    "Weigh (0.25g scale): perfumer's alcohol 40g, vanilla CO2 extract "
    "2.25g, tuberose absolute 1.75g, tonka bean absolute 1.75g, "
    "jasmine sambac absolute 1.5g, coffee CO2 extract 1.25g, cacao "
    "absolute 1g, bitter almond oil 0.5g (aromatics 10g).\n"
    "1. Pour alcohol into a clean dry glass bottle. Warm sealed "
    "tonka and cacao in warm water until pourable. Add vanilla, "
    "tonka, cacao, coffee; cap and swirl until dissolved.\n"
    "2. Add almond, then tuberose and jasmine sambac; swirl gently. "
    "Florals stay bright over coffee-cacao, with sweet "
    "almond-tonka-vanilla beneath.\n"
    "3. Label and date. Cure/macerate 4 weeks cool and dark; shake "
    "daily in week 1, then weekly. Rest 2 days, then decant into a "
    "spray bottle; if cloudy, rest another week — never add water.\n"
    "Patch-test one spray on unbroken skin inside your elbow and "
    "wait 24 hours; stop "
    "if it itches or reddens. Keep away from eyes, flame and "
    "children; never ingest. Do not raise the almond: a little "
    "carries."
)


def main() -> None:
    assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
