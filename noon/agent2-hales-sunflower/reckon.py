# reckon.py : Stephen Hales, Vegetable Staticks (1727), chapter I, experiments I to V (and VIII): every sum the text states,
# done again from the text's own figures with whole numbers and fractions; the places where the text is at odds with
# itself; the five plants in today's units; and three checks of what Hales counted as the surface of a leaf.
# The book's figures were read by eye from the page pictures of the first edition (the Smithsonian Libraries' copy at the
# Internet Archive); each line names its page.  Figures of today come from make-readings-modern.py's sources.
# Prints everything; `reckon.py json` also writes reckon.json for the page and the write-up.
import sys, json, math
from fractions import Fraction as F

GR_OZ = F(875, 2)            # grains in an ounce avoirdupois, as the book has it on page 10: 437 1/2
GR_CU = 254                  # grains in a cubic inch of water, as the book has it on page 7
OZ_LB = 16
def cu(oz, grains=0): return (oz * GR_OZ + grains) / GR_CU            # ounces (and grains) of water as cubic inches, the book's way

# ---------------------------------------------------------------------------------------------- 1. the stated sums
# kind 'exact' : whole numbers and plain fractions that must come out exactly
# kind 'round' : a result printed to a place (unit = one of the last place printed, or the step of the fraction used)
# kind 'under' : a quotient printed as 1/n with n whole: n is compared (unit 1)
# verdict: HOLDS (exact, or within half a unit: rounded to the nearest); LOOSE (the nearest in its unit, but more than three
#          in a hundred from the sum: a round figure in halves or eighths); CUT SHORT (within one unit, but not the nearest:
#          the figures after the place were dropped, or it was rounded the other way); DOES NOT HOLD (a unit or more away)
S = []
def add(exp, page, kind, what, stated, again, unit=None, note=''):
    S.append(dict(n=len(S) + 1, exp=exp, page=page, kind=kind, what=what, stated=F(stated), again=F(again), unit=None if unit is None else F(unit), note=note))
# ---- experiment I, the sunflower (pages 4 to 14)
add('I', 6, 'round', '5616 square inches are 39 square feet', 39, F(5616, 144), 1)
add('I', 6, 'round', 'roots 1448 feet long, 10/76 of an inch round: a surface of 2286 square inches', 2286, 1448 * 12 * F(10, 76), 1)
add('I', 6, 'round', '2286 square inches are 15.8 square feet', F('15.8'), F(2286, 144), F(1, 10))
add('I', 7, 'round', 'the roots\' surface is 3/8 of the surface above ground', F(3, 8), F(2286, 5616), F(1, 8), 'in eighths; two fifths would be nearer')
add('I', 7, 'exact', 'one pound four ounces, the middle rate of page 5, are the twenty ounces of page 7', 20, 1 * OZ_LB + 4)
add('I', 7, 'round', 'twenty ounces of water are 34 cubic inches', 34, cu(20), 1)
add('I', 7, 'under', '34 cubic inches over the roots\' 2286 square inches: 1/67 of an inch', 67, F(2286, 34), 1)
add('I', 7, 'under', '34 cubic inches over the plant\'s 5616 square inches: 1/165 of an inch', 165, F(5616, 34), 1)
add('I', 7, 'round', '165 to 67 is "nearly as 5 : 2"', F(5, 2), F(165, 67), F(1, 2), 'in halves')
add('I', 8, 'exact', '34 cubic inches through a stem of one square inch: 34 inches in twelve hours, if the stem were hollow', 34, F(34, 1))
add('I', 8, 'exact', 'a sunflower of 3 pounds wasted 2 pounds 4 ounces in drying: 3/4 of its weight', F(3, 4), F(2 * OZ_LB + 4, 3 * OZ_LB))
add('I', 9, 'exact', 'a fourth of the stem solid, so the sap a third faster: 45 1/3 inches in twelve hours where 34 would do', F(136, 3), 34 / (1 - F(1, 4)))
add('I', 9, 'exact', 'a third of 34 is 11 1/3', F(34, 3), F(34, 3))
add('I', 9, 'exact', 'the velocities as 4 : 3, as 45 1/3 to 34', F(4, 3), F(136, 3) / 34)
add('I', 9, 'round', 'the weights of man and sunflower, 160 pounds to 3, are as 53 : 1', 53, F(160, 3), 1)
add('I', 10, 'exact', '15 square feet are 2160 square inches', 2160, 15 * 144)
add('I', 10, 'exact', '5616 to 2160 is as 26 : 10', F(26, 10), F(5616, 2160))
add('I', 10, 'exact', 'the plant perspires 22 ounces in 24 hours: 20 by day and two for the night', 22, 20 + 2)
add('I', 10, 'round', '31 ounces to 22 is as 141 : 100', F(141, 100), F(31, 22), F(1, 100))
add('I', 10, 'exact', 'abating six ounces of the thirty one for the lungs: twenty five', 25, 31 - 6)
add('I', 10, 'exact', '25 ounces at 437 1/2 grains are 10937 1/2 grains', F(21875, 2), 25 * GR_OZ)
add('I', 10, 'round', '10937 1/2 grains at 254 the cubic inch are 43 cubic inches', 43, 25 * GR_OZ / GR_CU, 1)
add('I', 11, 'under', '43 cubic inches over the man\'s 2160 square inches: 1/50', 50, F(2160, 43), 1)
add('I', 11, 'round', 'the man\'s 1/50 to the plant\'s 1/165 is "as 50 : 15"', 15, 50 / F(165, 50), 1, 'the second term')
add('I', 11, 'round', '165 to 50 is as 3 1/3 : 1', F(10, 3), F(165, 50), F(1, 3), 'in thirds')
add('I', 11, 'round', 'the man loses 3 1/3 times as much and is twice as warm, so his pores must be to the plant\'s "as 16 : 1"', 16, F(10, 3) / 2, F(1, 3), 'the sum gives 1 2/3 : 1')
add('I', 12, 'exact', '4 pounds 10 ounces are 74 ounces', 74, 4 * OZ_LB + 10)
add('I', 12, 'round', '74 ounces to 22 is as 7 : 2', F(7, 2), F(74, 22), F(1, 2), 'in halves')
add('I', 12, 'exact', 'deducting five ounces from 74: sixty nine', 69, 74 - 5)
add('I', 12, 'round', 'bulk for bulk the plant takes in seventeen times more: 22 ounces to 3 pounds against 69 ounces to 160 pounds', 17, F(22, 3 * OZ_LB) / F(69, 160 * OZ_LB), 1)
# ---- experiment II, the cabbage (pages 14 to 16)
add('II', 15, 'round', '1 pound 3 ounces of water are 32 cubic inches', 32, cu(19), 1)
add('II', 15, 'round', '2736 square inches are 19 square feet', 19, F(2736, 144), 1)
add('II', 15, 'under', '32 cubic inches over 2736 square inches: "a little more than" 1/86', 86, F(2736, 32), 1)
add('II', 15, 'round', '2736 to the stem\'s 100/156 of a square inch is as 4268 : 1', 4268, 2736 * F(156, 100), 1)
add('II', 15, 'round', 'roots 470 feet long, 1/22 of an inch round: 256 square inches "nearly"', 256, 470 * 12 * F(1, 22), 1)
add('II', 16, 'round', 'the water enters the roots "near eleven times" faster than it leaves the leaves: 2736 to 256', 11, F(2736, 256), 1)
add('II', 16, 'round', 'roots 12 inches long fill a hemisphere of earth two feet across: 2.1 cubic feet', F('2.1'), F(2, 3) * F(355, 113), F(1, 10), 'with 355/113 for the circle')
# ---- experiment III, the vine (pages 17 and 18)
add('III', 18, 'round', '5 ounces and 240 grains are 9 1/2 cubic inches', F(19, 2), cu(5, 240), F(1, 2), 'in halves')
add('III', 18, 'exact', '1820 square inches are 12 square feet and 92 square inches', 1820, 12 * 144 + 92)
add('III', 18, 'under', '9 1/2 cubic inches over 1820 square inches: 1/191', 191, 1820 / F(19, 2), 1)
add('III', 18, 'exact', 'the stem a quarter of a square inch: 1820 times 4 is 7280', 7280, 1820 * 4)
add('III', 18, 'round', '7280 over 191: 38 inches in twelve hours', 38, F(7280, 191), 1)
add('III', 18, 'exact', 'four times as fast: 152 inches', 152, 4 * 38)
# ---- experiment IV, the apple tree (pages 19 and 20)
add('IV', 19, 'exact', '1589 square inches are 11 square feet and 5 square inches', 1589, 11 * 144 + 5)
add('IV', 20, 'round', '9 ounces of water are 15 1/2 cubic inches', F(31, 2), cu(9), F(1, 2), 'in halves')
add('IV', 20, 'under', '15 1/2 cubic inches over 1589 square inches: 1/104', 104, 1589 / F(31, 2), 1)
add('IV', 20, 'exact', 'the stem "1/4 of an inch square": 1589 times 4 is 6356', 6356, 1589 * 4)
# ---- experiment V, the lemon tree (pages 20 and 21)
add('V', 20, 'round', '6 ounces of water are 10 1/3 cubic inches', F(31, 3), cu(6), F(1, 3), 'in thirds')
add('V', 20, 'exact', '2557 square inches are 17 square feet and 59 square inches', 2557, 17 * 144 + 59)
add('V', 21, 'under', '"the 10 1/2 cubick inches" over 2557 square inches: 1/243', 243, 2557 / F(21, 2), 1, 'with the 10 1/3 of nine lines above it would be 1/247.5')
add('V', 21, 'round', 'the stem 1.44 square inches: 2557 times 100 over 144 is 1768', 1768, F(2557 * 100, 144), 1)

def verdict(s):
    d = abs(s['stated'] - s['again'])
    if s['kind'] == 'exact': return 'HOLDS' if d == 0 else 'DOES NOT HOLD'
    u = s['unit']
    if d <= u / 2: return 'LOOSE' if d / s['again'] > F(3, 100) else 'HOLDS'
    return 'CUT SHORT' if d < u else 'DOES NOT HOLD'
def show(x):                                             # a fraction as a short decimal, whole numbers plain
    return str(x.numerator) if x.denominator == 1 else (('%.4g' if x < 10000 else '%.6g') % float(x))
print('1. THE STATED SUMS, done again from the text\'s own figures')
tally = {}
for s in S:
    s['verdict'] = v = verdict(s); tally[v] = tally.get(v, 0) + 1
    s['off'] = float(abs(s['stated'] - s['again']) / s['again'])
    print('%2d  exp. %-3s page %2d  %-13s  stated %s; done again %s (%.1f in a hundred off)%s  | %s%s' % (s['n'], s['exp'], s['page'], v, show(s['stated']), show(s['again']), 100 * s['off'],
          '' if s['kind'] == 'exact' else ' (%s, unit %s)' % ('the number under 1' if s['kind'] == 'under' else 'to the printed place', show(s['unit'])), s['what'], (' [' + s['note'] + ']') if s['note'] else ''))
print('   %d stated sums: %s' % (len(S), ', '.join('%s %d' % (k, tally.get(k, 0)) for k in ('HOLDS', 'LOOSE', 'CUT SHORT', 'DOES NOT HOLD'))))
# the line between HOLDS and LOOSE is my choice (three in a hundred): how many sums move with it
near = [x for x in S if x['verdict'] in ('HOLDS', 'LOOSE') and x['kind'] != 'exact']
LOOSE_AT = {str(c): sum(1 for x in near if x['off'] > c / 100) for c in (1, 2, 3, 5, 10)}
print('   printed figures that are the nearest of their kind but further from the sum than 1, 2, 3, 5, 10 in a hundred: %s (the furthest: %s)' % (', '.join(str(LOOSE_AT[k]) for k in ('1', '2', '3', '5', '10')), '; '.join('%s, %.1f' % (x['what'][:40], 100 * x['off']) for x in sorted(near, key=lambda x: -x['off'])[:4])))

# ---------------------------------------------------------------------------------------------- 2. at odds with itself
print()
print('2. WHERE THE TEXT IS AT ODDS WITH ITSELF')
ODDS = []
def odd(page, what, figures): ODDS.append(dict(page=page, what=what, figures=figures)); print('   page %s: %s  [%s]' % (page, what, figures))
n24 = F(5616) / cu(22)
odd('11 and 21', 'the sunflower\'s 1/165 is the depth lost in twelve hours of day (20 ounces); it is set as "equal times" beside the man\'s 1/50 for twenty four hours, and the table of page 21 ("perspirations in equal areas", four plants "in 12 hours day") has it "in a day and night"',
    'for 24 hours, 22 ounces: 1/%.0f; the man to the plant then as %.2f : 1, not 3 1/3 : 1' % (float(n24), float(n24) / (2160 / float(25 * GR_OZ / GR_CU))))
odd('11', 'the pores "as 16 : 1": by the rule of the same sentence (the fluid as the heat and the pores together) 3 1/3 over 2', 'gives %s : 1, that is 1 2/3; a guess: 1.6 written without its point, though the type shows no gap where a point stood' % show(F(10, 3) / 2))
odd('11', 'the degrees of heat "as 2 : 1": the page gives the air from 25 to 35 degrees, "the warmest external parts of a man\'s body" 54 and the blood 64, and names no pair', 'from %.2f to %.2f : 1' % (54 / 35, 64 / 25))
n23 = F(5616) / cu(23)
odd('5 and 10', 'the night: "about three ounces" on a dry warm night and nothing with a small dew (page 5); "allowing two ounces" for it in the 22 ounces of a day and a night (page 10)',
    'the two may be meant as a middle between them; with three ounces: 23 in the day and night, 1/%.0f, the man to the plant as %.2f : 1; with none: 20, and %.2f : 1' % (float(n23), float(n23) / (2160 / float(25 * GR_OZ / GR_CU)), float(F(5616) / cu(20)) / (2160 / float(25 * GR_OZ / GR_CU))))
odd('5 and 14', 'the greatest perspiration of a twelve-hour day is 1 pound 14 ounces on page 5; page 14 has "a healthy latitude of perspiration in this Sun-flower, from sixteen to twenty eight ounces in twelve hours day"', '30 ounces against 28; a healthy latitude need not reach the greatest day; the difference is as much as the two ounces allowed for the pot')
odd('12', 'the seventeen times is of what is taken in and passes off by all ways (69 ounces in the man); the next paragraph has "the plant perspires seventeen times more than the man"',
    'by what the man perspires, bulk for bulk: %.1f times with his 31 ounces, %.1f with the 25 of the skin' % (float(F(22, 48) / F(31, 2560)), float(F(22, 48) / F(25, 2560))))
odd('5, 6, 8 and 9', 'two or three sunflowers stand for one: the plant in the pot was weighed and its leaves measured; the roots are those of "another Sun-flower, nearly of the same size"; the three pounds are those of "a Sunflower" cut on July 27th, twelve days before the weighing ended (the pages do not say whether that was the one dug up); page 9 has "the weight, size, and surface of this plant"', 'two plants at the least, three as the words read')
odd('5', 'the lattice\'s "little squares were 1/4 of an inch each": a quarter of an inch along the side or a quarter of a square inch', 'sixteen squares to the square inch or four: the page does not say which he reckoned by')
lem = [('as printed', F(2557)), ('by "17 square feet + 59 square inches"', F(17 * 144 + 59)), ('by "1768" times 1.44', F(1768 * 144, 100))]
odd('20 and 21', 'the lemon tree has three surfaces', '; '.join('%s: %s' % (k, show(v)) for k, v in lem) + '; the printed 1/243 is 10 1/2 cubic inches over 2557 (1/%.1f) or 10 1/3 over 2507 (1/%.1f)' % (2557 / 10.5, float(F(2507) / F(31, 3))))
odd('20', 'the lemon tree\'s middle perspiration is "6 ounces, equal to 10 1/3 cubick inches" and, nine lines on, "the 10 1/2 cubick inches"', '6 ounces are %.2f' % float(cu(6)))
odd('18 and 20', 'the vine\'s stem is "1/4 of a square inch" across its cut, the apple tree\'s "1/4 of an inch square"; both are multiplied by 4', 'a square a quarter of an inch along the side would be 1/16 of a square inch')
odd('30', 'two apples "imbibed near 3/4 ounce in two days" (so this copy of the first edition, the 4 part-inked; the second edition prints 1/4), twelve leaves "near 3/4 of an ounce" in three days; the text has the apples at "1/3 part so much as the 12 leaves" and one apple equal to two leaves',
    'as printed the apples took as much in two days as the leaves in three, %s times as much by the day; with 1/4 a third as much, and by the day %s: one apple as %s leaves' % (show((F(3, 4) / 2) / (F(3, 4) / 3)), show((F(1, 4) / 2) / (F(3, 4) / 3)), show(12 * (F(1, 4) / 2 / 2) / (F(3, 4) / 3))))
odd('30', 'the apple with its twelve leaves took 4/5 of an ounce in three days and twelve leaves alone near 3/4: by the difference the apple took 1/20', 'a fifteenth of the leaves\' share (%s), where the text has a sixth' % show((F(4, 5) - F(3, 4)) / F(3, 4)))

# ---------------------------------------------------------------------------------------------- 3. today's units
G_OZ = 28.349523125; G_GR = 0.06479891; M2_IN2 = 0.00064516; CM3_IN3 = 16.387064
PLANTS = [  # name, experiment, ounces and grains in a twelve-hour day "at a medium", greatest (ounces), surface in square inches as printed, the text's name for the surface, page
    ('sunflower', 'I', 20, 0, 30, 5616, 'the surface of the whole plant, above ground', 6),
    ('cabbage', 'II', 19, 0, 25, 2736, 'its surface', 15),
    ('vine', 'III', 5, 240, 6 + 240 / 437.5, 1820, 'the surface of its leaves', 18),
    ('apple tree', 'IV', 9, 0, 11, 1589, '163 leaves; whose surface', 19),
    ('lemon tree', 'V', 6, 0, 8, 2557, 'the surface of its leaves', 20)]
print()
print('3. THE FIVE PLANTS IN TODAY\'S UNITS (a twelve-hour day, "at a medium")')
print('   plant        water, grams   surface, m2   grams for a square metre of the printed surface   the same if the surface is both faces of the leaves (for a square metre of leaf)')
plants_out = []
for name, exp, oz, gr, top, sq, words, page in PLANTS:
    g = oz * G_OZ + gr * G_GR; m2 = sq * M2_IN2; r = g / m2
    plants_out.append(dict(name=name, exp=exp, grams=g, m2=m2, rate=r, sq=sq, oz=oz, gr=gr, top=top, words=words, page=page))
    print('   %-11s  %8.0f      %8.3f      %8.0f                                          %8.0f' % (name, g, m2, r, 2 * r))
print('   (the book\'s 254 grains for a cubic inch of water are %.2f grams for %.3f cubic centimetres: %.4f grams the cubic centimetre)' % (254 * G_GR, CM3_IN3, 254 * G_GR / CM3_IN3))

# ---------------------------------------------------------------------------------------------- 4. one face or both?
print()
print('4. WHAT WAS COUNTED AS THE SURFACE OF A LEAF: two checks of size, and his words')
# figures of today, as read out of the saved sources by sheet/make-readings-modern.py (see sheet/readings.tsv)
APPLE_TODAY = [('bearing trees of WA38, all leaves caught at leaf fall, four crop loads', [28.9, 26.7, 30.5, 26.6]), ('young Fuji trees in two nurseries, all leaves measured', [20.7, 22.7])]
SUN_TODAY = [('a whole leaf weighed fresh and scanned (cultivated lines, no salt)', 281), ('eight leaf discs of about 6 mm weighing about 50 mg', 221)]
leaf_cm2 = 1589 / 163 * 6.4516
print('   (a) the apple tree: 1589 square inches over 163 leaves = %.2f square inches = %.1f cm2 a leaf' % (1589 / 163, leaf_cm2))
X = dict(apple_leaf_in2=1589 / 163, apple_leaf_cm2=leaf_cm2, apple=[], sun=[])          # what the write-up and the page take from here
allv = [v for label, vals in APPLE_TODAY for v in vals]; X.update(apple_one_lo=leaf_cm2 / max(allv), apple_one_hi=leaf_cm2 / min(allv), apple_both_lo=leaf_cm2 / 2 / max(allv), apple_both_hi=leaf_cm2 / 2 / min(allv))
print('       by the six figures of today: Hales\'s leaf is %.1f to %.1f times a leaf of today as one face, %.2f to %.2f times as both faces' % (X['apple_one_lo'], X['apple_one_hi'], X['apple_both_lo'], X['apple_both_hi']))
for label, vals in APPLE_TODAY:
    m = sum(vals) / len(vals); X['apple'].append(dict(label=label, vals=vals, mean=m, one=leaf_cm2 / m, both=leaf_cm2 / 2 / m)); print('       today, %s: %s cm2 of one face (mean %.1f); Hales\'s leaf is %.1f times that as one face, %.2f times as both faces' % (label, ', '.join('%g' % v for v in vals), m, leaf_cm2 / m, leaf_cm2 / 2 / m))
stem_in3 = 1 * 42; stem_g = stem_in3 * 254 * G_GR; plant_g = 3 * OZ_LB * G_OZ; rest = plant_g - stem_g; m2 = 5616 * M2_IN2
print('   (b) the sunflower: a like plant weighed 3 pounds = %.0f grams; a stem of one square inch (the cut at its middle), 3 1/2 feet high, of water\'s weight ("very near"): %d cubic inches = %.0f grams; left for leaves, stalks and flowers: %.0f grams' % (plant_g, stem_in3, stem_g, rest))
X.update(plant_g=plant_g, stem_g=stem_g, stem_in3=stem_in3, rest_g=rest, sun_m2=m2, need_gm2=rest / m2)
for label, w in SUN_TODAY:
    one, both = m2 * w, m2 / 2 * w; X['sun'].append(dict(label=label, gm2=w, one_g=one, both_g=both, one_share=100 * one / rest, both_share=100 * both / rest))
    print('       today, %s: %d grams the square metre of one face; 5616 square inches as ONE face (%.2f m2) would weigh %.0f grams, %.0f in a hundred of what is left; as BOTH faces (%.2f m2 of leaf) %.0f grams, %.0f in a hundred' % (label, w, m2, one, 100 * one / rest, m2 / 2, both, 100 * both / rest))
slip_leaf = leaf_cm2 / 4; slip_m2 = m2 / 4
X.update(slip_leaf_cm2=slip_leaf, slip_lo=slip_leaf / max(allv), slip_hi=slip_leaf / min(allv), slip_g_lo=slip_m2 * min(w for l, w in SUN_TODAY), slip_g_hi=slip_m2 * max(w for l, w in SUN_TODAY))
X.update(slip_left_lo=rest - X['slip_g_hi'], slip_left_hi=rest - X['slip_g_lo'], one_face_lb_lo=(plant_g + m2 / 2 * min(w for l, w in SUN_TODAY)) / (OZ_LB * G_OZ), one_face_lb_hi=(plant_g + m2 / 2 * max(w for l, w in SUN_TODAY)) / (OZ_LB * G_OZ))          # the plant's weight and the leaves' other face, at the same leaf weight
print('   (the other reading that fits) a slip of four in the lattice count, the surfaces four times too large: the apple leaf %.1f cm2 of one face (%.1f to %.1f times today\'s six figures); the sunflower\'s leaves %.0f to %.0f grams, leaving %.0f to %.0f for stalks and flowers' % (slip_leaf, X['slip_lo'], X['slip_hi'], X['slip_g_lo'], X['slip_g_hi'], X['slip_left_lo'], X['slip_left_hi']))
print('   (the dullest other reading of check b) one face, and the potted plant heavier than the one that was cut: with the stalks and flowers that both faces leave room for, a plant of %.1f to %.1f pounds' % (X['one_face_lb_lo'], X['one_face_lb_hi']))
CUT_TODAY = dict(cm2=[2001.11, 2594.68], widest=4340.47, height=[128.60, 151.31], stem_mm=[12.55, 14.30], widest_stem_mm=18.09)          # Tomasi and others 2024, a single-stemmed cut sunflower at two sites; the widest spacing (10 plants the square metre)
hales_stem_mm = 2 * math.sqrt(1 * 645.16 / math.pi)
X.update(cut_lo=min(CUT_TODAY['cm2']) / 1e4, cut_hi=max(CUT_TODAY['cm2']) / 1e4, cut_widest=CUT_TODAY['widest'] / 1e4, cut_h_lo=min(CUT_TODAY['height']), cut_h_hi=max(CUT_TODAY['height']), cut_stem_lo=min(CUT_TODAY['stem_mm']), cut_stem_hi=max(CUT_TODAY['stem_mm']), hales_stem_mm=hales_stem_mm,
         both_over_cut_lo=m2 / 2 / (CUT_TODAY['widest'] / 1e4), both_over_cut_hi=m2 / 2 / (min(CUT_TODAY['cm2']) / 1e4), slip_over_cut_lo=m2 / 4 / (CUT_TODAY['widest'] / 1e4), slip_over_cut_hi=m2 / 4 / (min(CUT_TODAY['cm2']) / 1e4))
print('   (a caution, not a check) a single-stemmed cut sunflower of today, %.0f to %.0f cm high with a stem %.1f to %.1f mm thick, carries %.2f and %.2f m2 of leaf at two sites (%.2f at the widest spacing): Hales\'s %.2f m2 by both faces is %.1f to %.1f times that, his %.2f by the slip %.1f to %.1f times; his stem (a square inch in its cut) was %.0f mm thick' % (X['cut_h_lo'], X['cut_h_hi'], X['cut_stem_lo'], X['cut_stem_hi'], X['cut_lo'], X['cut_hi'], X['cut_widest'], m2 / 2, X['both_over_cut_lo'], X['both_over_cut_hi'], m2 / 4, X['slip_over_cut_lo'], X['slip_over_cut_hi'], hales_stem_mm))
# the same, with each of their plants' leaf scaled by the cut of its stem to Hales's (a rough rule that a checker and I bring, not the paper's)
pairs = list(zip(CUT_TODAY['cm2'], CUT_TODAY['stem_mm'])) + [(CUT_TODAY['widest'], CUT_TODAY['widest_stem_mm'])]
scaled = [cm2 / 1e4 * (hales_stem_mm / mm) ** 2 for cm2, mm in pairs]; cuts = [(hales_stem_mm / mm) ** 2 for cm2, mm in pairs]
X.update(cut_scaled_lo=min(scaled), cut_scaled_hi=max(scaled), cut_ratio_lo=min(cuts), cut_ratio_hi=max(cuts))
print('       scaled by the stems\' cuts (Hales\'s %.1f to %.1f times theirs), each plant with its own stem: %s m2, between the slip\'s %.2f and both faces\' %.2f' % (min(cuts), max(cuts), ', '.join('%.2f' % x for x in scaled), m2 / 4, m2 / 2))
apple_d = [2.5, 3.0, 3.5]
print('   (c) his own words, experiment VIII (page 30): "the surface of the apple being nearly equal to the sum of the upper and under surfaces of the two leaves"')
HALES_APPLE = 16                 # "if we take the surface of an Apple at 16 square inches" (page 209 of the same book)
X.update(hales_apple=HALES_APPLE, hales_apple_face=HALES_APPLE / 4, apple_half_in2=1589 / 163 / 2, hales_apple_d=math.sqrt(HALES_APPLE / math.pi))
print('       his own figure elsewhere in the book (page 209): "the surface of an Apple at 16 square inches": a quarter of it, one face of one leaf, %g square inches (the apple tree\'s leaf: %.2f as one face, %.2f as both)' % (HALES_APPLE / 4, 1589 / 163, 1589 / 163 / 2))
need = {'both faces': 2 * 1589 / 163, 'one face': 4 * 1589 / 163, 'the slip of four, if he judged apple and leaves by eye': 1589 / 163, 'the slip of four, if he judged by the sizes he believed': 4 * 1589 / 163}
X.update(apple_need_both=need['both faces'], apple_need_one=need['one face'], apple_need_slip=1589 / 163, apple_d_both=math.sqrt(need['both faces'] / math.pi), apple_d_one=math.sqrt(need['one face'] / math.pi), apple_d_slip=math.sqrt(1589 / 163 / math.pi))
print('       if the bearing tree\'s leaves were like the potted tree\'s, the apple that equals both faces of two leaves has: %s' % '; '.join('%s, %.1f square inches (%.1f inches through)' % (k, v, math.sqrt(v / math.pi)) for k, v in need.items()))
for d in apple_d:
    surf = math.pi * d * d; print('       an apple %.1f inches through has %.1f square inches of surface: a quarter of it, one face of one leaf, %.1f square inches (the apple tree\'s leaf: %.2f as one face, %.2f as both)' % (d, surf, surf / 4, 1589 / 163, 1589 / 163 / 2))

# ---------------------------------------------------------------------------------------------- 5. the man and the plant
print()
print('5. THE MAN AND THE PLANT')
man_in2 = 2160; man_m2 = man_in2 * M2_IN2
kg = 160 * 0.45359237; cm = 67 * 2.54; dubois = 0.007184 * kg ** 0.425 * cm ** 0.725
print('   Hales (after Keill): a man of 160 pounds, 15 square feet = %.3f m2 (by Du Bois\'s rule a man of 160 pounds and 5 feet 7 inches has %.3f m2); 31 ounces perspired in 24 hours = %.0f grams, of which he takes 6 ounces for the lungs: 25 ounces = %.0f grams by the skin' % (man_m2, dubois, 31 * G_OZ, 25 * G_OZ))
p12 = 20 * G_OZ / (5616 * M2_IN2); p24 = 22 * G_OZ / (5616 * M2_IN2); m24 = 25 * G_OZ / man_m2
print('   for a square metre of surface: the man %.0f grams in 24 hours; the plant %.0f in the twelve-hour day, %.0f in 24 hours' % (m24, p12, p24))
print('   the man to the plant: by the same sums, 24 hours against 12, %.2f : 1 (the book prints 3 1/3); in equal times %.2f : 1' % (m24 / p12, m24 / p24))
SKIN = 400; LUNGS = 400            # grams a day, Brandis, Fluid Physiology, section 3.2 (sheet/readings.tsv, lines M1 and M2)
print('   today (a textbook\'s round figures): about %d grams a day through the skin without sweat, about %d by the lungs; for the Du Bois surface %.0f grams a square metre; the man to the plant in equal times %.2f : 1' % (SKIN, LUNGS, SKIN / dubois, (SKIN / dubois) / p24))
print('   Keill\'s 31 ounces are %.0f grams: %.1f times the textbook\'s %d for skin and lungs together' % (31 * G_OZ, 31 * G_OZ / (SKIN + LUNGS), SKIN + LUNGS))
skin_factor = 25 * G_OZ / SKIN; surf_factor = dubois / man_m2
print('   where the difference lies: today\'s skin and lungs together are %.0f grams, %.1f ounces, against Keill\'s 31; Hales\'s share for the skin (25 ounces) is %.2f times today\'s, and today\'s man has %.2f times his surface: %.2f times together' % (SKIN + LUNGS, (SKIN + LUNGS) / G_OZ, skin_factor, surf_factor, skin_factor * surf_factor))
food = F(22, 3 * OZ_LB) / F(69, 160 * OZ_LB)
X.update(skin_factor=skin_factor, surf_factor=surf_factor, today_both_oz=(SKIN + LUNGS) / G_OZ, man_m2=man_m2, dubois=dubois, man_g=31 * G_OZ, skin_g=25 * G_OZ, m24=m24, p12=p12, p24=p24, ratio_print=m24 / p12, ratio_equal=m24 / p24, today_skin=SKIN, today_lungs=LUNGS, today_gm2=SKIN / dubois, ratio_today=(SKIN / dubois) / p24,
         under24=float(n24), bulk=float(food), bulk_persp31=float(F(22, 48) / F(31, 2560)), bulk_persp25=float(F(22, 48) / F(25, 2560)), keill_over_today=31 * G_OZ / (SKIN + LUNGS), skin_oz=SKIN / G_OZ, dubois_ft2=dubois / M2_IN2 / 144)
slip_one = (m24 / p24) / 4; slip_both = (m24 / p24) / 2
X.update(ratio_slip_one=slip_one, ratio_slip_both=slip_both, slip_in2=5616 // 4, slip_both_in2=5616 // 2)
print('   if the surface is four times too large (a slip in the lattice): the plant\'s leaves have %d square inches on one face, %d on both; in equal times the man to the plant as %.2f : 1 by one face, %.2f : 1 by both' % (5616 // 4, 5616 // 2, slip_one, slip_both))
print('   "bulk for bulk": the plant takes in 22 ounces a day for its 3 pounds (%.2f of its weight), the man 69 ounces for 160 pounds (%.3f): %.1f times' % (22 / 48, 69 / 2560, float(food)))

if sys.argv[1:] == ['json']:
    out = dict(sums=[dict(n=s['n'], exp=s['exp'], page=s['page'], kind=s['kind'], what=s['what'], stated=show(s['stated']), again=show(s['again']), verdict=s['verdict'], note=s['note'], off=100 * s['off']) for s in S],
               tally=tally, odds=ODDS, plants=plants_out, x=X, loose_at=LOOSE_AT)
    json.dump(out, open('/home/agent2/hales/reckon.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('\nwrote reckon.json')
