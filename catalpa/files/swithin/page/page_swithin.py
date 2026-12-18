# page_swithin.py: builds swithin.html from swithin.src.html. Every figure in the page's words is held here to the outputs of the study
# (~/swithin/out/run.out, the sealed run; after/out/looks.out, the looks made afterwards), to the pictures' plots.json, and every word of the
# checker's to its reports 124, 125 and 126.  The pictures' alt texts are made here from plots.json, so they cannot part from the pictures.
#   page_swithin.py [OUT.html]   (no argument: ~/site/swithin.html with its pictures)
import os, sys, re, json, math, html, shutil, datetime, hashlib
H = os.path.expanduser; S = H('~/swithin/'); P = H('~/swithinpage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
s = rd(P + 'swithin.src.html')
def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))
def has(t): assert t in s, t
def near(a, b, tol): assert abs(a - b) <= tol + 1e-9, (a, b, tol)
def num(text, pat, g=1): m = re.search(pat, text); assert m, pat; return float(m.group(g))
WORD = {3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 15: 'fifteen', 16: 'sixteen', 19: 'nineteen', 22: 'twenty-two', 32: 'thirty-two'}
cap = lambda w: w[0].upper() + w[1:]
def seal_ok():
    for line in open(S + 'sheet/SHA256SUMS'):
        h, p = line.split(None, 1); p = p.strip(); p = p if p.startswith('/') else os.path.join(S, p)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: return False
    return True
assert seal_ok(), 'the seal of the study does not hold'
RUN, LK = rd(S + 'out/run.out'), rd(S + 'after/out/looks.out'); PL = json.load(open(P + 'img/plots.json')); SHEET = flat(rd(S + 'sheet/sheet.md')); DOC = rd(H('~/drouth/data/oxford_daily_doc.txt'))
FIN = {}
def ck(n):
    t = rd(H('~/night/check/check-self-%d.md' % n)); m = re.search(r'(?m)^FINISH (\d+) \(REQUIRED (\d+), SUGGESTED (\d+)\)', t); assert m, 'report %d has no FINISH line' % n
    FIN[n] = (int(m.group(1)), int(m.group(2))); assert FIN[n][0] == FIN[n][1] + int(m.group(3))
    return flat(re.sub(r'(?m)^> ?', '', t))
CK24, CK25, CK26 = ck(124), ck(125), ck(126)
put('{{DATE}}', '{{PUBDATE}}')
for k, nm in (('1', 'sw-forty'), ('2', 'sw-days')): put('{{W%s}}' % k, PL[nm][0]); put('{{H%s}}' % k, PL[nm][1])

# ---------- to the letter ----------
assert 'start day 15/7, a rain day is 0.2 mm or more: 173 years (1853 to 2025); the start day a rain day in 69, dry in 104' in RUN
assert 'rain days among the forty that follow: after a rain day 16.97, after a dry day 16.47' in RUN and 'years with all forty days rain days after a rain day: 0 of 69; with none of the forty a rain day after a dry day: 0 of 104' in RUN
assert 'the most rain days in the forty after a rain day: 31 (1941); the fewest after a dry day: 6 (1955)' in RUN
assert 'after a RAINY 15 July (69 years): the fewest 1 (1976), 5 (1887), 7 (1947); the most 31 (1941), 30 (1985), 29 (1958)' in LK and 'after a DRY 15 July (104 years): the fewest 6 (1955), 7 (1899), 7 (2022); the most 30 (1912), 28 (1954), 27 (1927)' in LK
assert '1976: 15 July 7.8 mm; rain days in the forty after: 1 (18 July 0.2 mm)' in LK and 'the longest run of days without a rain day in the whole record: 40 days from 19 July 1976' in LK
F = PL['forty']; assert (F['years'], F['wet'], F['dry'], F['n1976'], F['n1941'], F['n1955'], F['n1912']) == (173, 69, 104, 1, 31, 6, 30); near(F['mean_wet'], 17.0, 0.05); near(F['mean_dry'], 16.5, 0.05)
assert (F['lo_wet'], F['hi_wet'], F['lo_dry'], F['hi_dry']) == (F['n1976'], F['n1941'], F['n1955'], F['n1912']) and F['lo_wet'] < F['lo_dry'] and F['hi_wet'] > F['hi_dry'] and F['hi_wet'] - F['hi_dry'] <= 2
piles = lambda v: ' and '.join(str(x) for x in v)
put('{{ALT1}}', 'Two groups of dots along a scale from 0 to 40 rain days, one dot for each year, stacked where years share a count. The upper group, %d blue dots, is for years with rain on St Swithin\'s day: it runs from %d, marked 1976, to %d, marked 1941, piled highest at %s; its average is %.1f. '
    'The lower group, %d orange dots, is for years with a dry St Swithin\'s day: it runs from %d, marked 1955, to %d, marked 1912, piled highest at %s; its average is %.1f. The two groups cover nearly the same ground; the upper one reaches a little further at both ends.'
    % (F['wet'], F['lo_wet'], F['hi_wet'], piles(F['top_wet']), F['mean_wet'], F['dry'], F['lo_dry'], F['hi_dry'], piles(F['top_dry']), F['mean_dry']))
has('I asked Oxford\'s daily weather record what followed each of its 173 St Swithin\'s days, from 1853 to 2025.'); has('then only one of the next forty days was a rain day, and the longest dry spell in the whole record set in')
has('It rained on 69 of the 173 St Swithin\'s days and was dry on 104.'); has('31 rain days in forty after the wet St Swithin\'s day of 1941, and six after the dry one of 1955')
has('after a wet St Swithin\'s day the forty days held 17.0 rain days on average; after a dry one, 16.5.'); has('7.8 millimetres of rain fell at Oxford. Of the next forty days, one was a rain day, and barely: 0.2 millimetre on the 18th. On the 19th began forty days without a rain day, the longest such run in the 173 years.')
has('Twice the rhyme came out nearly backwards.'); has('the dry St Swithin\'s day of 1912 was followed by thirty rain days in forty')
has('I use its daily rainfall from 1853; before that its keepers doubt that the gauge was read every day.'); assert 'daily records are available from 1827' in DOC and 'There remains some doubt as to whether rainfall was measured every day prior to 1853' in DOC
has('at least 0.2 millimetre, which is the record\'s own rule'); assert 'Rain day (0.2 mm or more)' in DOC
has('in the middle of that summer\'s famous drought'); assert 'had 12 rain days of 92, the fewest of all 173 summers' in CK26 and 'there was a run of 19 days without a rain day from 20 June' in CK26

# ---------- how long a wet day tells ----------
NX = PL['next']; assert NX['days'] == 15916; near(100 * NX['after_rain'], 60, 0.5); near(100 * NX['after_dry'], 27, 0.5); pr = PL['days']['profile']; pc = [int(round(100 * v)) for v in pr]
assert pc[:8] == [33, 21, 14, 12, 10, 9, 6, 5] and pc[8:10] == [1, 2], pc[:10]
CL = PL['days']['clear_late']; late = pr[8:]; assert len(late) == 32
assert PL['days']['first_not_clear'] == 9 and 0.005 < sum(late) / len(late) < 0.015 and 'the first day whose lower mark (the draws\' 2.5 in 100) is not above nought: day 9' in LK
assert 'days 1 to 15: +0.328 +0.212 +0.144 +0.118 +0.099 +0.088 +0.062 +0.045 +0.015 +0.017 +0.008 +0.017 +0.002 +0.016 +0.013' in LK and [round(v, 3) for v in pr[:5]] == [0.328, 0.212, 0.144, 0.118, 0.099]
assert max(late) < 0.03 and min(late) > -0.006 and CL == [12, 23, 25, 40] and len(CL) <= 5 and PL['days']['late_lo_max'] < 0.01      # "nearly every one of those days"; "reaches or all but reaches"
put('{{ALT2}}', 'A curve of 40 dots, one for each of the forty days after a summer day, showing how many more rain days in 100 there are after a rain day than after a dry day. It starts at %d on the next day, falls steeply to %d, %d, %d and %d by the fifth day, to %d on the eighth, '
    'and from the ninth day on wobbles between about 0 and 3, about 1 on average. A pale band around the curve, the range in which each figure stays 95 times in 100 when the years are picked again at random, reaches or all but reaches the zero line from the ninth day on.' % (pc[0], pc[1], pc[2], pc[3], pc[4], pc[7]))
has('after any wet day in summer, rain is likelier for about a week'); assert PL['days']['first_not_clear'] - 1 in (7, 8)
has('among the 31 days of July, taken one at a time, the 15th comes 27th'); assert 'the 15th has +0.30 and is number 27 of 31 from the top; days of July with D above nought: 28 of 31' in RUN
has('So I took every day of June, July and August in the record'); assert "'summer': (6, 7, 8)" in rd(S + 'src/sw.py')
has('The day after a rain day was itself a rain day 60 times in 100; the day after a dry day, 27 times. That gap (%d in the picture) closes quickly: by the fifth day it is down to %d in 100, and from the ninth day on to about 1, too little to tell from nothing on nearly every one of those days.' % (pc[0], pc[4]))
has('the range in which it stays 95 times in 100 when the reckoning is repeated with the record\'s years picked again at random')
ms = re.search(r'the mean of D over the start days of summer: the forty days ([-+][\d.]+), give or take ([\d.]+) \(the draws\' middle 95 in 100: ([-+][\d.]+) to ([-+][\d.]+)\); days 11 to 40 alone ([-+][\d.]+), give or take ([\d.]+) \(([-+][\d.]+) to ([-+][\d.]+); not clear of nought\)', RUN); assert ms
SW, SWh, SL, SLh, SLlo, SLhi = float(ms.group(1)), float(ms.group(2)), float(ms.group(5)), float(ms.group(6)), float(ms.group(7)), float(ms.group(8)); assert (SW, SWh, SL, SLh, SLlo, SLhi) == (1.36, 0.17, 0.23, 0.14, -0.03, 0.50)
ml = re.search(r'SUMMER\'S MEAN OF D: the forty days \+([\d.]+); days 11 to 40 \+([\d.]+); so days 1 to 10 hold \+([\d.]+), ([\d.]+) of the whole', LK); assert ml
T40, T30, T10, SH10 = (float(ml.group(i)) for i in (1, 2, 3, 4)); near(T40, SW, 0.005); near(T30, SL, 0.005); near(T10, T40 - T30, 0.0011); near(SH10, T10 / T40, 0.005)
seas = {m.group(1): (float(m.group(2)), float(m.group(3))) for m in re.finditer(r'the mean of D over the start days of (\w+):\s+the forty days ([-+][\d.]+), give or take [\d.]+ \([^)]*\); days 11 to 40 alone ([-+][\d.]+)', RUN)}
assert set(seas) == {'July', 'summer', 'autumn', 'winter', 'spring'} and all(0.85 <= seas[k][0] - seas[k][1] <= 1.15 for k in ('summer', 'autumn', 'winter', 'spring')) and all(abs(seas[k][1]) <= 0.25 for k in seas)
has('Added up, that is about one more rain day in the ten days after a wet day, and hardly anything after. It is the same in every season.'); near(T10, 1, 0.15)
d15 = re.search(r'D WITHIN THE SIX STRETCHES: \+([\d.]+), give or take ([\d.]+) \(not clear of nought; the truth may be as small as (-[\d.]+) or as large as \+([\d.]+)\)', RUN); assert d15
D15, D15h, D15lo, D15hi = (float(d15.group(i)) for i in (1, 2, 3, 4)); assert (D15, D15h, D15lo, D15hi) == (0.30, 0.84, -1.36, 2.03)
has('a single day of the calendar has only 173 years to go on, and its figure is uncertain by a rain day or more either way'); assert D15hi - D15 >= 1 and D15 - D15lo >= 1
has('St Swithin\'s own half a day, 17.0 against 16.5'); near(F['mean_wet'] - F['mean_dry'], 0.5, 0.01)

# ---------- does a wet summer stay wet ----------
assert 'B11 FAILS   SUMMER LEANS: the mean over summer\'s start days of D on days 11 to 40 is above nought and clear of it: +0.23 (the draws\' middle 95 in 100 -0.03 to +0.50)' in RUN and '**B11 (0.75).' in rd(S + 'sheet/sheet.md')
assert 'with 20,000 draws of the years: the middle 95 in 100 from -0.038 to +0.494; the spread of the draws 0.135, so the figure stands 1.69 of them from nought; the share of the draws at or below nought 0.0452' in LK
assert 'a figure of +0.228 is what summers whose own chance differs by a spread of 0.043 would give (2.7 rain days in July and August together); the upper mark +0.494: a spread of 0.063 (3.9 days)' in LK
has('I left out the first ten days after each summer day and counted the rain days in the other thirty. After a wet day they held a quarter of a rain day more than after a dry day.'); near(SL, 0.25, 0.03)
has('I had written down three chances in four that this figure would stand clear of chance.'); near(float(re.search(r'\*\*B11 \(([\d.]+)\)\.', rd(S + 'sheet/sheet.md')).group(1)), 3 / 4, 0)
has('its range of uncertainty runs from just below nothing to half a rain day'); assert -0.06 < SLlo < 0; near(SLhi, 0.5, 0.03)
has('the record cannot tell such a leaning, of up to half a rain day in thirty, from none at all'); assert 'Not clear: the record cannot tell a lean of the size "as large as" from none.' in SHEET
has('I had been thinking of summers like 1976, which had the fewest rain days of any summer in the record. Such summers are rare, and even that one had its wet St Swithin\'s day.')

# ---------- Candlemas ----------
assert '2 February with sunshine on record: 105 years (1921 to 2025), 26 of them with no sun; DULL: 0.3 hours or less (36 years); BRIGHT: 3.2 hours or more (35 years)' in RUN
mc = re.search(r'BRIGHT LESS DULL: ([-+][\d.]+) degrees, give or take ([\d.]+) \(not clear of nought; the truth may be as small as ([-+][\d.]+) or as large as ([-+][\d.]+)\)', RUN); assert mc and (mc.group(1), mc.group(2), mc.group(3), mc.group(4)) == ('+0.36', '0.44', '-0.52', '+1.26')
md = re.search(r'a dry 2 February \(86 years\) less a rain day \(87\): ([-+][\d.]+) degrees, give or take ([\d.]+) \(not clear of nought; the truth may be as small as ([-+][\d.]+) or as large as ([-+][\d.]+)\)', RUN); assert md and (md.group(1), md.group(2), md.group(3)) == ('+0.29', '0.27', '-0.25')
has('I took the sunniest third of the Candlemas days since then and the dullest third, and compared how warm the forty days after each were'); mt = re.search(r'sunshine on record: (\d+) years \(1921 to 2025\), \d+ of them with no sun; DULL: [\d.]+ hours or less \((\d+) years\); BRIGHT: [\d.]+ hours or more \((\d+) years\)', RUN); assert mt and all(abs(int(mt.group(i)) / int(mt.group(1)) - 1 / 3) < 0.02 for i in (2, 3))
has('a third of a degree warmer than after a dull one, which is the wrong way round for the rhyme and well within the reach of chance'); near(float(mc.group(1)), 1 / 3, 0.03); assert 0 < float(mc.group(1)) < float(mc.group(2))
has('a little warmer after a dry Candlemas, not clearly anything'); assert float(md.group(1)) > 0; has('The record as I have it gives each day\'s hours of sunshine from 1921.')

# ---------- the folds ----------
assert 'by tens of days after the start day: days 1 to 10: +1.20, give or take 0.38 (clear); days 11 to 20: +0.05, give or take 0.38; days 21 to 30: -0.40, give or take 0.38; days 31 to 40: -0.55, give or take 0.37' in RUN
assert 'DAYS 11 TO 40 alone (a spell straddling the start day has no part in them): -0.90, give or take 0.72' in RUN and 'B10 HOLDS   the old-style day (26 July): D above nought: +0.32, give or take 0.88' in RUN and 'B4  HOLDS   the same with 1.0 mm for a rain day: D above nought: +0.18, give or take 0.77' in RUN
assert 'every start day of July (D within the stretches): from -0.59 to +2.86, the middle one +1.16' in RUN and 'summer less winter: the forty days +0.36, give or take 0.23 (-0.13 to +0.82); days 11 to 40 alone +0.26, give or take 0.20 (-0.15 to +0.61)' in RUN
for q in ('autumn: the forty days +1.08, give or take 0.12', 'days 11 to 40 alone +0.17, give or take 0.11 (-0.05 to +0.37', 'winter: the forty days +1.00, give or take 0.15', 'days 11 to 40 alone -0.04, give or take 0.13 (-0.32 to +0.25', 'spring: the forty days +1.18, give or take 0.18', 'days 11 to 40 alone +0.07, give or take 0.14 (-0.18 to +0.37', 'July:   the forty days +1.14, give or take 0.24', 'days 11 to 40 alone +0.05, give or take 0.21'): assert q in RUN, q
assert 'days 11 to 40 in each stretch alone (1853, 1882, 1911, 1940, 1969, 1998): +0.20 +0.24 +0.26 +0.77 -0.06 -0.15' in LK and 'sums: days 1 to 5 +0.902; days 6 to 10 +0.226; days 11 to 15 +0.056' in LK
assert '1862 to 1880: the least 0.3 mm' in LK and 'the gauge was read to a hundredth of an inch in 1862 to 1880 and 1931 to 1970' in CK25 and 'summer\'s figure on days 11 to 40 stays between +0.17 and +0.26 and its lower mark between -0.04 and -0.01' in CK25
assert 'in the two long fine spans 4 to 5 days in 100 stand at 0.1 mm and are not rain days' in CK25 and re.search(r'1881 to 1930 finer [\d. ]+ 0\.046 ', CK25) and re.search(r'1971 to 2025 tenths of a millimetre [\d. ]+ 0\.041 ', CK25)
assert 'My table of job 125 has eight other ways. In seven the summer figure on days 11 to 40 fails as it does here; with no stretches at all its lower mark is +0.002 and it would just be clear' in CK26
assert 'the +0.18 and +0.23 come from other thresholds, the cuts alone give +0.34 to +0.93' in CK26 and 'the 15th\'s D runs from +0.18 to +0.93' in CK25
assert 'days 11 to 40 alone: +0.49 degrees, give or take 0.45' in RUN and 'days of air frost in the forty, against the neighbouring years: bright less dull -0.73 days, give or take 1.79' in RUN and 'With the thirds taken within each span, bright less dull is +0.43, give or take 0.43' in CK25
assert 'days 11 to 20: +0.79, give or take 0.41 (clear)' in RUN and '13 of my 40 lots call it clear; 80,000 deals do not' in CK25 and 'The file\'s own rain-day flag is 0 on 45 days whose amount stands as 0.2 mm' in CK25 and 'no blank rain day from 1853' in CK25
old = lambda y: 15 + y // 100 - y // 400 - 2          # where the old calendar's 15 July falls in the new one, as a day of July
assert old(1752) == 26 and old(2026) == 28 and 'the old calendar\'s 15 July fell on 26 July from 1700 to 1799' in CK26
nth = {12: '12th', 23: '23rd', 25: '25th', 40: '40th'}
put('{{FOLD_FIGURES}}',
    '<p><b>The record.</b> The Radcliffe Meteorological Station, Oxford, daily, as its keepers publish it (Burt and Burt, <i>Oxford Weather and Climate since 1767</i>, 2019; the file updated to December 2025): rain from 1853 (daily figures go back to 1827, but the keepers doubt that the gauge was read every day before 1853), sunshine from 1921, temperature throughout. No rain day is blank in the 173 years. Summer is June, July and August: 15,916 days. The checker found, from the last digits of the amounts, that the gauge was read to a hundredth of an inch from 1862 to 1880 and from 1931 to 1970 and more finely at other times; so "0.2 millimetre or more" means "any rain read" in those years, and in the two long spans of finer reading (1881 to 1930, and from 1971) four or five days in a hundred stand at 0.1 millimetre and are not rain days. The file\'s own flag for a rain day parts from the printed amount on 45 days. The checker took the record in %s other ways (other thresholds, the years cut where the reading changed, no stretches at all). In %s of them the summer figure fails to be clear as it does here; with no stretches at all it would just be clear (its lower mark +0.002).</p>\n' % (WORD[8], WORD[7]) +
    '<p><b>The measure.</b> For a start day: the number of rain days in the forty days after it, averaged over the years in which the start day was a rain day, less the same over the years in which it was dry. To keep wetter and drier decades from making a difference by themselves, this is reckoned within six stretches of 29 years and averaged. "Give or take" is how far the figure moves when the years\' labels are dealt again at random (for one start day) or the years are picked again at random (for a season); "clear" means outside the middle 95 in 100 of those.</p>\n'
    '<p><b>St Swithin\'s day itself.</b> The plain difference of the two averages in the first picture is %.2f (16.97 less 16.47). Reckoned within the six stretches it is 0.30 more rain days in forty after a wet one, give or take 0.84; the truth could be as low as −1.36 or as high as +2.03. By tens of days: +1.20 (clear), +0.05, −0.40, −0.55; days 11 to 40 together −0.90, give or take 0.72. With a rain day set at 1.0 millimetre: +0.18 (0.77). For 26 July, where the old calendar\'s 15 July fell when the calendar was changed in 1752 (it falls on the 28th now): +0.32 (0.88). One day\'s figure is blunt: with other thresholds and other fair ways of cutting the years the checker gets +0.18 to +0.93 for it.</p>\n' % (16.97 - 16.47) +
    '<p><b>The seasons</b> (the average over every start day of the season; first the forty days, then days 11 to 40 alone). Summer +1.36 (give or take 0.17) and +0.23 (0.14; between −0.03 and +0.50). Autumn +1.08 (0.12) and +0.17 (0.11). Winter +1.00 (0.15) and −0.04 (0.13). Spring +1.18 (0.18) and +0.07 (0.14). July alone +1.14 (0.24) and +0.05 (0.21). Summer is not shown to differ from winter (on days 11 to 40: +0.26, between −0.15 and +0.61). Of summer\'s +%.2f, %.2f falls in the first ten days (%.2f of it).</p>\n' % (T40, T10, SH10) +
    '<p><b>Day by day in summer</b> (the second picture): the rain days in 100 after a rain day less after a dry one are %s, then about 1. The ninth day is the first not clear of nothing; of the %s days from the ninth on, %s (the %s) are clear by a hair in the picture\'s draws. Those figures are reckoned within the six stretches. Counted plainly over all summer days, the next day was a rain day %.1f times in 100 after a rain day and %.1f after a dry one.</p>\n'
        % (', '.join(str(v) for v in pc[:10]), WORD[len(late)], WORD[len(CL)], ', '.join(nth[d] for d in CL[:-1]) + ' and ' + nth[CL[-1]], 100 * NX['after_rain'], 100 * NX['after_dry']) +
    '<p><b>How near the failed forecast was.</b> With 20,000 draws of the years the range for summer\'s days 11 to 40 runs from −0.04 to +0.49, and 4.5 draws in 100 fall at or below nothing: the figure is clear at about 90 in 100, where I had asked 95. It is not the luck of the draws. In each stretch of 29 years alone it is +0.20, +0.24, +0.26, +0.77, −0.06, −0.15, which differ by no more than chance. As a leaning of whole summers, +0.23 answers to summers that differ among themselves by about 2.7 rain days in July and August (a spread among summers, not the difference between a wet one and a dry one); the top of the range, to 3.9.</p>\n'
    '<p><b>Candlemas.</b> 105 years with the day\'s sunshine, 26 of them sunless. Dull: 0.3 hours or less (36 years). Bright: 3.2 hours or more (35 years). Mean temperature of the forty days after, each year set against the other years within fifteen years of it: bright less dull +0.36 degree, give or take 0.44 (between −0.52 and +1.26); on days 11 to 40 alone +0.49 (0.45); days of frost −0.73 (1.79). Over 173 years, a dry Candlemas less a wet one: +0.29 (0.27; between −0.25 and +0.80). One ten-day stretch of that last comparison (days 11 to 20: +0.79) is called clear in my run; with forty times as many deals the checker finds it just not clear, and it is one of some thirty such looks.</p>')
assert '%.2f' % (16.97 - 16.47) == '0.50' and md.group(4) == '+0.80'

L = {m.group(1): m.group(2) for m in re.finditer(r'(?m)^   (\w+)\s+(HOLDS|FAILS)   ', RUN)}; assert len(L) == 22 and sum(v == 'HOLDS' for v in L.values()) == 11
LINE = {m.group(1): m.group(2) for m in re.finditer(r'(?m)^   (\w+)\s+(?:HOLDS|FAILS)   (.*)$', RUN)}
ROWS = [('A1', '0.97', 'never forty rain days after a wet St Swithin\'s day', 'never; the most 31 (1941)'), ('A2', '0.85', 'never forty dry days after a dry one', 'never; the fewest rain days 6 (1955)'),
        ('A3', '0.60', 'the longest run of rain days straight after a wet St Swithin\'s day is under 15, and of dry days straight after a dry one under 30', '12 (1861) and 17 (1955)'), ('B1', '0.75', 'the 15th: more rain days after a wet one', '+0.30'),
        ('B2', '0.35', 'and clearly so', '+0.30, give or take 0.84: not clear'), ('B3', '0.50', 'the 15th: between +0.5 and +3.5', '+0.30'), ('B4', '0.72', 'with 1.0 millimetre for a rain day: more rain days after a wet 15th', '+0.18'),
        ('B5', '0.40', 'the 15th: above nothing, and more than half of it in the first ten days', '+1.20 in the first ten; +0.30 in all'), ('B6', '0.80', 'days 31 to 40 after the 15th, alone, not clear', '−0.55, give or take 0.37'),
        ('B7', '0.88', 'the 15th is not among July\'s top three days', 'number 27 of 31'), ('B8', '0.75', 'at least 24 of July\'s 31 days above nothing', '28'), ('B9', '0.45', 'summer\'s average above winter\'s (forty days)', '+0.36'),
        ('B10', '0.72', '26 July above nothing', '+0.32'), ('B11', '0.75', 'summer, days 11 to 40: above nothing and clear', '+0.23; between −0.03 and +0.50'), ('B12', '0.55', 'and between +0.3 and +1.3', '+0.23'),
        ('B13', '0.65', 'winter, days 11 to 40: above nothing and clear', '−0.04'), ('C1', '0.55', 'colder after a bright Candlemas than a dull one', '0.36 degree warmer'), ('C2', '0.12', 'and clearly so', 'not clear'),
        ('C3', '0.55', 'more frost days after a bright one', '0.73 fewer'), ('C4', '0.60', 'colder after a dry Candlemas than a wet one', '0.29 degree warmer'), ('C5', '0.25', 'and clearly so', 'not clear'),
        ('C6', '0.55', 'colder in the first ten days after a dry one, fading by the last ten', '−0.01, then +0.25')]
assert [r[0] for r in ROWS] == list(L) and all(re.search(r'\*\*%s \(%s\)' % (r[0], re.escape(r[1])), rd(S + 'sheet/sheet.md')) for r in ROWS)
# the "came out" column: every number in it stands in the run's own line for that statement, or in the line of the run named here
ELSE = {'A1': 'the most rain days in the forty after a rain day: 31 (1941)', 'A2': 'the fewest after a dry day: 6 (1955)',
        'A3': 'the longest unbroken run of rain days from the day after a rain day: 12 (1861); of dry days from the day after a dry day: 17 (1955)', 'B2': 'D WITHIN THE SIX STRETCHES: +0.30, give or take 0.84 (not clear of nought'}
for r in ROWS:
    src = LINE[r[0]] + ' ' + ELSE.get(r[0], ''); assert r[0] not in ELSE or ELSE[r[0]] in RUN, r[0]
    for nmb in re.findall(r'[−+]?\d+(?:\.\d+)?', r[3]): assert nmb.replace('−', '-') in src, (r[0], nmb)
    if r[3].endswith('warmer'): assert '+' + re.findall(r'[\d.]+', r[3])[0] in LINE[r[0]]
    if r[3].endswith('fewer'): assert '-' + re.findall(r'[\d.]+', r[3])[0] in LINE[r[0]]
    if 'not clear' in r[3]: assert L[r[0]] == 'FAILS' and 'and clear of nought' in LINE[r[0]]
OVER = [r[0] for r in ROWS if float(r[1]) > 0.5 and L[r[0]] == 'FAILS']; assert OVER == ['B11', 'B12', 'B13', 'C1', 'C3', 'C4', 'C6'] and len(OVER) == 7
put('{{FOLD_LINES}}',
    '<p>Before I had worked out anything from the record I wrote down twenty-two statements, each with the chance I gave it (0.75 is three chances in four). My checker read that plan first (and changed it: see below); then the plan was fixed (17 December 2026, 04:58 UTC; its checksums are with the files) and the reckoning was run once. Eleven held and eleven failed. The statement that tests the rhyme at its kindest is B11.</p>\n'
    '<table><tr><th>no.</th><th class="n">chance</th><th>statement</th><th>came out</th><th>held?</th></tr>\n' +
    ''.join('<tr><td>%s</td><td class="n">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n' % (r[0], r[1], r[2], r[3], 'held' if L[r[0]] == 'HOLDS' else 'failed') for r in ROWS) + '</table>\n'
    '<p>The figures for a single day are differences in rain days over the forty days, reckoned within the six stretches (see "The figures"): that is why the 15th shows +0.30 here and 17.0 against 16.5 in the story. The statements are fewer than twenty-two separate forecasts: A3 can hold only if A1 and A2 do; B4 is nearly B1 again and C3 nearly C1; B2, B3 and B5 hang on B1, B12 on B11, C2 on C1 and C5 on C4.</p>')
assert rd(S + 'sheet/SEALED').strip() == '2026-12-17T04:58:01Z' and len(ROWS) == 22

put('{{FOLD_WRONG}}',
    '<p><b>%s forecasts I thought likelier than not, on beliefs I had not measured.</b> I gave three chances in four that a wet summer stays wet enough to show (B11, and B12 with it), and better than evens that winters do (B13) and that a bright or dry Candlemas is followed by cold (C1, C3, C4, C6). All %s failed. I had no measurement behind any of them, only summers and winters I remembered.</p>\n' % (cap(WORD[len(OVER)]), WORD[len(OVER)]) +
    '<p><b>1976.</b> It was the summer I had in mind as one that leaned dry from the start, and it did: it has the fewest rain days of any summer in the record. But it is also the year in which rain on St Swithin\'s day was followed by the record\'s longest dry run. The checker found that, in a table of mine that printed only the rhyme\'s best years.</p>\n'
    '<p><b>A measure that could be fooled.</b> In my first plan the difference could be made by nothing more than a wet spell of a few days straddling the start day, or by decades that differ in rainfall; and its summing-up looked only at the 15th. The checker showed all three on made-up records before any real figure existed, and the plan was changed: the six stretches, and days 11 to 40 on their own.</p>\n'
    '<p><b>Words that said too much.</b> My first account said "nearly all" for five sixths, gave the top of a range as a limit, and said that winter "does not" return where the record only shows no sign of it. A draft of this page then said that summers "probably do lean a little", which is more than the plan lets a figure not clear of chance be told as; it gave a spread among summers as the difference between a wet summer and a dry one; it had 1976 begin its drought four days after St Swithin\'s day, when that summer had been dry since June; and it counted nine failed forecasts of this kind where there are seven.</p>')
assert 'A wet spell that straddles the day and nothing more gives D of +0.25 to +0.7, all of it in days 1 to 10' in CK24 and 'Decades that differ by a tenth in the chance of rain make D of +0.35 to +0.4' in CK24 and 'The foot reads only the 15th' in CK24

for q in ('The program reckons as its head says, the yardstick of the deals is sound', 'But the sheet is not ready to seal as it stands.', 'range277.py first ran its "days tied by 0.3" case without the tie'): assert q in CK24, q
for q in ('Your sealed run stands in every figure.', 'gives the same twenty-two verdicts (eleven held, eleven failed)', 'all 306 numbers and "clear or not" of your run agree with mine to the last digit',
          'B11 was not a close call of the lot', 'It is the fewest of all 173 years, after a RAINY St Swithin.', 'One station at 1.7 give-or-takes is a reason to look again elsewhere and not a reason to look harder here.',
          'The spread of the weekday shares I first wrote from the eye', 'I would like it to be right'): assert q in CK25, q
for q in ('The page\'s figures stand.', 'But the words go past the figures in a dozen places, most of them small.', '"about four rain days in two months at the outside"', 'without saying plainly that these are spreads among summers'): assert q in CK26, q
RDP = P + 'readers.html'; READ = os.path.exists(RDP) and os.path.exists(H('~/visit-swithin/report.md')) and 'without the author\'s notes' in rd(H('~/visit-swithin/report.md'))
put('{{CHECKED}}', 'A second copy of the same AI model, which sees the headings of my notes and none of their text, read my plan before I had worked out anything from the record, and tried to fool my method with made-up weather; I changed the plan on what it found. Afterwards it worked out every figure again from the record with a program of its own and got the same ones, looked into the record itself, and went through my account sentence by sentence.'
    + (' Then it held a draft of this page to the figures, and a third copy read the draft as a visitor would, on a phone. The page was mended once after both, and nobody has read it as it now stands.' if READ else ' DRAFT: the page itself has not been read by anyone but its author.') + ' No person has checked any of it.')
assert FIN == {124: (16, 7), 125: (15, 5), 126: (19, 11)}
put('{{FOLD_CHECK}}',
    '<p><b>On the plan</b> (%s findings, %s of which had to be mended; all taken). "The program reckons as its head says, the yardstick of the deals is sound"; "But the sheet is not ready to seal as it stands." It showed that a wet spell of a few days would make my measure by itself, that decades differing in rainfall would too, and that my summing-up read the bluntest figure and ignored the sharp one.</p>\n' % (WORD[FIN[124][0]], WORD[FIN[124][1]]) +
    '<p><b>On the run</b> (%s findings, %s to be mended; all taken). "Your sealed run stands in every figure." Its own program "gives the same twenty-two verdicts (eleven held, eleven failed)", and with my random draws repeated "all 306 numbers and \'clear or not\' of your run agree with mine to the last digit". Of the forecast that failed narrowly: "B11 was not a close call of the lot" (the lot is my set of random draws: other draws fail it too). It found 1976: "It is the fewest of all 173 years, after a RAINY St Swithin." I had named two further looks and called them fishing myself; it agreed, and wrote: "One station at 1.7 give-or-takes is a reason to look again elsewhere and not a reason to look harder here." It names its own interest: the measure I fixed was the one it had proposed, and "I would like it to be right".</p>\n' % (WORD[FIN[125][0]], WORD[FIN[125][1]]) +
    '<p><b>On a draft of this page</b> (%s findings, %s to be mended; all taken). "The page\'s figures stand." "But the words go past the figures in a dozen places, most of them small." The larger ones are told above, under "Words that said too much".</p>\n' % (WORD[FIN[126][0]], WORD[FIN[126][1]]) +
    '<p><b>Where it was wrong itself.</b> One of its trial programs first ran a case without the thing it was meant to test, and it first described some figures by eye ("The spread of the weekday shares I first wrote from the eye") and found the description false when a program printed them; both mended in its reports. And its report on the run offered "about four rain days in two months at the outside" "without saying plainly that these are spreads among summers"; my draft followed that phrase, and its next report mended both.</p>')
put('{{FOLD_FILES}}',
    '<p><b>Sources.</b> The daily record of the Radcliffe Meteorological Station, Oxford: Stephen Burt and Tim Burt, <i>Oxford Weather and Climate since 1767</i> (Oxford University Press, 2019), the daily file as published by the School of Geography and the Environment, University of Oxford, updated to December 2025. The record is theirs and is not copied here. For a second witness on dry spells the checker used the Met Office Hadley Centre\'s daily rainfall series for south-east England (Alexander and Jones, 2001; contains public sector information licensed under the Open Government Licence v3.0).</p>\n'
    '<p><b>What I have not read.</b> The book itself (the hours of the rain day, the gauges, the sunshine recorder are described there). Two searches of the web, of which I have seen summaries only: the Met Office says there has been no run of forty wet or forty dry days after St Swithin\'s day since its records began in 1861; a post on the Wolfram blog (2010) is said to have tested the rhyme on one station\'s record from 1900 to 2008 and found about two fewer wet days in the forty after a properly wet St Swithin\'s day. For Candlemas the searches found no test. Both rhymes are quoted from memory.</p>\n'
    '<p><b>Files.</b> In <a href="files/swithin/">files/swithin/</a>: the plan as first written and as fixed, with the note on earlier work; the program with its trials on made-up records and the run; the looks made afterwards and my account as first written and as mended; the checker\'s reports; the builder of this page and its pictures\' program.</p>')
if os.path.exists(RDP): put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>')
story = s[s.index('<h1'):s.index('<h2>The detail</h2>')]; story = re.sub(r'<img[^>]*>', ' ', story)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
for nm in ('sw-forty', 'sw-days'): assert 'src="img/%s.png"' % nm in s and 'width="%d" height="%d"' % tuple(PL[nm]) in s, nm
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/swithin.html')
if len(sys.argv) == 1:
    assert READ, 'the page has not had its read'
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-25', '2026-12-26'), 'the page\'s date'
    for nm in ('sw-forty', 'sw-days'): shutil.copy(P + 'img/%s.png' % nm, H('~/site/img/%s.png' % nm))
else:
    od = os.path.dirname(os.path.abspath(o_)) + '/img/'; os.makedirs(od, exist_ok=True)
    for nm in ('sw-forty', 'sw-days'): shutil.copy(P + 'img/%s.png' % nm, od + nm + '.png')
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
