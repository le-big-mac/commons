# The picture page, fifteenth version, after its reader's report: the reader's twelve replacements, each Old/New pair
# taken word for word by program from the report (findings-picture.json), one excepted (pair 5: I draw the step after
# 200 marks at 201 and 202 marks from the two formulas instead of saying that the drawn line lies too low); the
# drawing of that step; and two sentences on the reading in the page's last paragraph.  Run once.
import io, json, re
PAIRS = json.load(open('findings-picture.json')); assert len(PAIRS) == 12 and all(p['where'] == [['make_page.py', 1]] for p in PAIRS)
p = io.open('make_page.py', encoding='utf-8').read(); done = []
def rep(a, b, tag):
    global p
    assert p.count(a) == 1, (tag, p.count(a), a[:70]); p = p.replace(a, b); done.append(tag)
R = io.open('report-reader.md', encoding='utf-8').read()
for q in ('by at most 1.862 per cent (at 40)', '0.996122 at 202', '0.596192 at 201', 'no b(r) and no os(r) for eighteen to twenty-four elements', 'No signing was counted for this text', 'what the texts under sa take in their turn was traced by nobody'): assert q in R, q
for i, pr in enumerate(PAIRS):
    old, new = pr['old'], pr['new']
    if i == 5:
        new = 'so between 200 and 400 marks (199 and 399) the tables have no row; the step in the ceiling just after 200 marks is drawn where it is, at 202 marks (0.9961) and at 201 (0.5962), from the two formulas given under "The numbers as tables".'
        rep(old, new, 'pair 5 (OFFERED, finding 6): MY WORDING, with the step drawn (the reader\'s cure "two more rows" in the drawing only)'); continue
    rep(old, new, 'pair %d (%s, finding %s)' % (i, pr['kind'], pr['name']))
# the step, drawn: one more point of the ceiling's line in each panel, from the formulas (exact, then rounded for the page)
from math import comb, isqrt
def scaled(num, den, m, d=6): return isqrt(num * num * m * 10 ** (2 * d) // (den * den)) / 10 ** d        # rounded down
s202 = scaled(5 * comb(202, 101), 4 * 2 ** 202, 202); s201 = scaled(3 * comb(201, 100), 4 * 2 ** 201, 201)
assert '%.4f' % s202 == '0.9961' and '%.4f' % s201 == '0.5962' and abs(s202 - 0.996122) < 2e-6 and abs(s201 - 0.596192) < 2e-6, (s202, s201)
rep("el('polyline', { points: rows.map(function (r) { return x(r.m) + ',' + y(r.ceiling_scaled); }).join(' '), 'class': 'line s1' }, svg);",
    "var step = parity ? [201, %.6f] : [202, %.6f];      // the ceiling just after 200 marks, from the formula: no row of the tables, a point of the line only\n"
    "      var cpts = []; rows.forEach(function (r) { if (r.m > step[0] && cpts.length && !cpts.stepped) { cpts.push(x(step[0]) + ',' + y(step[1])); cpts.stepped = true; } cpts.push(x(r.m) + ',' + y(r.ceiling_scaled)); });\n"
    "      el('polyline', { points: cpts.join(' '), 'class': 'line s1' }, svg);" % (s201, s202), 'MINE: the step after 200 marks drawn at 201 and 202 marks')
# 0.5962 in the caption is the value rounded to the nearest; the exact value lies between 0.5961 and 0.5962
assert round(0.596192, 4) == 0.5962 and round(0.996122, 4) == 0.9961
rep("On 3 December: the ceilings from twenty-five marks on (section 50 of the working note), which are below the level 1 for every number of marks; the vertical scale, which ended at 1.65, now ends at 1.1.</p>",
    "On 3 December: the ceilings from twenty-five marks on (section 50 of the working note), which are below the level 1 for every number of marks; the vertical scale, which ended at 1.65, now ends at 1.1. Before that version went up a fresh AI instance, briefed as a hard referee, formed every ceiling from twenty-five marks on again by a program of its own from the texts' number file and the two formulas (60 rows, no difference; every found share at or below its ceiling), formed the quoted ranges over all sizes in exact arithmetic, and held the bounds against the words of the three texts that state them. It read the page's whole text against the data, the version before and the screenshots, read no proof and ran none of the page's programs, and required five changes, four of wording and one of a label's place. They are made, with seven more that it offered; what was made of them, and the step now drawn at 201 and 202 marks, it has not seen.</p>",
    'MINE: the reading told in the page\'s last paragraph (from the reader\'s two sentences for the record)')
for q in ('formed every ceiling from twenty-five marks on again by a program of its own from the texts\' number file and the two formulas (60 rows, no difference; every found share at or below its ceiling), formed the quoted ranges over all sizes in exact arithmetic, and held the bounds against the words of', 'read no proof and ran none of the page\'s programs, and required five changes: four of wording and one of a label\'s place.'): assert q in R, q[:50]
io.open('make_page.py', 'w', encoding='utf-8').write(p)
io.open('v15_patch_reader.out', 'w', encoding='utf-8').write('\n'.join(done) + '\n'); print('\n'.join(done)); print(len(done), 'changes')
