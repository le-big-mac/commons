# page_halley.py: builds halley.html from halley.src.html. Every figure in the page's words is held here to the outputs of the study
# (~/halley/out/run.out, after/out/looks.out, after/out/looks2.out), to the picture's plots.json, every quotation of Halley to my record of
# what I read on the scan, the historian's sentence to the saved abstract, and every word of the checker's to its report 113.
#   page_halley.py [OUT.html]   (no argument: ~/site/halley.html with its picture)
import os, sys, re, json, math, html, shutil, datetime, hashlib
H = os.path.expanduser; S = H('~/halley/'); P = H('~/halleypage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
s = rd(P + 'halley.src.html')
def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))
def has(t): assert t in s, t
def near(a, b, tol): assert abs(a - b) <= tol + 1e-9, (a, b, tol)
def seal_ok(listfile, base):
    for line in open(listfile):
        h, p = line.split(None, 1); p = os.path.join(base, p.strip())
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: return False
    return True
assert seal_ok(S + 'sheet/SHA256SUMS-halley', S), 'the seal of the study does not hold'
RUN, L1, L2, L3 = rd(S + 'out/run.out'), rd(S + 'after/out/looks.out'), rd(S + 'after/out/looks2.out'), rd(S + 'after/out/looks3.out'); PL = json.load(open(P + 'img/plots.json'))
SC = flat(rd(S + 'after/held-to-scan.md')); PRIOR = flat(rd(S + 'sheet/prior.md')); HPM = flat(rd(S + 'lit/prior/hpm-db.txt')).replace('\u2019', "'")
CK = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-113.md')))); assert re.search(r'(?m)^FINISH \d', rd(H('~/night/check/check-self-113.md')))
put('{{DATE}}', '{{PUBDATE}}')

# ---------- his words ----------
for q in ('lately communicated to this Honourable Society by Mr. Justell, wherein both the Ages and Sexes of all that die are monthly delivered, and compared with the number of the Births, for Five Years last past',
          'there were born 6193 Persons, and buried 5869', 'Thus it appears, that the whole People of Breslaw does consist of 34000 Souls, being the Sum Total of the Persons of all Ages in the Table',
          'is about 9000, or 9/34', '560 to 7 or 80 to 1', '377 to 68', 'between 57 and 58 Years', 'it being 100 to 1 that a Man of 20 dies not in a year, and but 38 to 1 for a Man of 50',
          'the present Fund lately granted to their Majesties, giving 14 per Cent. per Annum, or at the rate of 7 years purchase for a Life; when young Lives, at the usual rate of Interest, are worth above 13 years Purchase',
          'which hitherto has been only done by an imaginary Valuation', 'being the short Result of a not ordinary number of Arithmetical Operations', 'having found some Compendia for the Work',
          'It is very far from the Sea', 'the Number of the People was wanting', 'That the Ages of the People dying was not to be had', 'Accession of Strangers who die therein', 'when we suppose the elder Life of Forty certainly to be expired',
          '348 do die yearly in the first Year of their Age', 'born per Annum 1238', 'or 14112 for the third year, so 0, 8396. to 0,00008123', 'whereas one of 36 is worth but 11', 'As 661 in 531 in 445 or 156190995'):
    assert q in SC, q
has('"lately communicated to this Honourable Society", the Royal Society of London, "by Mr. Justell, wherein both the Ages and Sexes of all that die are monthly delivered, and compared with the number of the Births, for Five Years last past"'); has('"there were born 6193 Persons, and buried 5869"')
has('"that the whole People of Breslaw does consist of 34000 Souls, being the Sum Total of the Persons of all Ages in the Table"'); has('"very far from the Sea"'); has('"hitherto has been only done by an imaginary Valuation"'); has('"the short Result of a not ordinary number of Arithmetical Operations"')
has('"the present Fund lately granted to their Majesties, giving 14 per Cent. per Annum, or at the rate of 7 years purchase for a Life; when young Lives, at the usual rate of Interest, are worth above 13 years Purchase"')
has('"about 9000, or 9/34"'); has('"or 80 to 1"'); has('"between 57 and 58 Years"'); has('"100 to 1 that a Man of 20 dies not in a year, and but 38 to 1 for a Man of 50"'); has('"found some Compendia for the Work"'); has('"worth above 13 years Purchase"'); has('"one of 36 is worth but 11"')
for q in ('their Learned Author Dr. Newman of Breslaw', 'for every third, fourth or fifth Year of Age, as occasion shall require', 'these Logarithms being added to the Logarithms of the present Value of Money payable after so many Years', '1238 being in that time reduced to 616', 'nearly 15000 Persons above 16 and under 45', 'which is but little more than a sixth part', 'I shall shortly give you such a Table of Logarithms'): assert q in SC, q
has('"their Learned Author Dr. Newman of Breslaw"'); has('"for every third, fourth or fifth Year of Age, as occasion shall require"')
m3 = re.search(r'the nearest of these eighteen forms over 20 to 70: .*? \(greatest difference ([\d.]+), (\d+) of 11 within 0\.005\)', L3).groups(); n5 = [int(x) for x in re.findall(r'\| [\d.]+, (\d+) of 11', L3)]; assert len(n5) == 18 and max(n5) <= 2 and float(m3[0]) > 0.15
has('I tried the plainest forms of such a reckoning, and none gives them; at ages 1 and 10 his prices are the full yearly sum.')
has('the 1,238 born each year'); has('348 of each year\'s born died before their first birthday'); has('often counted the first such table made from a real population'); assert 'arguably the first in the world based on population data' in PRIOR or 'first' in PRIOR

# ---------- the table and what he works from it ----------
assert 'THE GATE: the typed table gives his twelve sums of seven ages and, with his 107 after 84, his total of 34000' in RUN
has('My typing of the 84 ages gives all twelve of his sums and, with the 107 persons he gives for all the ages after 84 together, his 34,000.'); has('1,000 in their first year of life, 855 in their second, and so down to 20 in their eighty-fourth')
T = {int(a): int(v) for a, v in (l.split('\t') for l in rd(S + 'data/table.tsv').splitlines() if l and not l.startswith('#'))}; assert (T[1], T[2], T[84], len(T)) == (1000, 855, 20, 84) and (T[25], T[26], T[10], T[11], T[50], T[51]) == (567, 560, 661, 653, 346, 335)
assert 'p. 601: under 18: 11997 (he: 11997); above 56: 3950 (he: 3950); together 15947 (he: 15947); the residue to 34000: 18053 (he: 18053); half 9026.5 (he: 9027)' in RUN
assert 'p. 601: a person of 25: 567 living, 560 of 26: 560 to 7, or 80.0 to 1' in RUN and 'the difference 68: 5.54 to 1 (he: 377 to 68 or 5 1/2 to 1)' in RUN and 'the table has 272 at 57 and 262 at 58' in RUN
assert 'two lives of 18 and 35 after 8 years: 610 and 490; dead 50 and 73 (he: 610, 490, 50, 73); 610 x 490 = 298900 (he: 298900); 50 x 73 = 3650 (he: 3650); the difference 295250 (he: 295250); living 560 and 417 (he: 560, 417)' in RUN
has('He counts 11,997 persons under 18 and 3,950 above 56, which leaves 18,053 between'); has('Of 567 persons aged 25 the table has 560 alive a year later; seven have died; so it is 560 to 7'); has('A man of 40 lives seven years more at 377 to 68.'); has('His example for two lives together is right in all seven of its figures.')
has('reckoned again every figure he works from it'); assert 'made every figure' not in s and 'The first life table' not in s and 'a new thing' not in s

# ---------- small things ----------
assert 'a man of 20 dies not in a year: 592 to 6, or 98.7 to 1' in RUN and 'a man of 50 dies not in a year: 335 to 11, or 30.5 to 1' in RUN and re.search(r'a man of 46\s+37\.7 to 1', L1)
has('the table makes it 99 to 1 at 20, which he rounds, and 30½ to 1 at 50: of 346 persons, 335 alive a year on and 11 dead'); has('It is one digit from 30, and it is also what the table gives for a man of 46.')
assert 'year 3: dead [21, 24, 28] (he: [21, 24, 28]); the product 14112 (he: 14112); 0.8396 x 14112 / 156190995 = 0.00007586 (he: 0.00008123) NOT SO: his fourth term asks a product of 15111 (15112 would give 0.00008123)' in RUN
has('one line multiplies 21 by 24 by 28 and prints the product rightly as 14112. That is to be multiplied by 0,8396, the worth today of a pound paid in three years, and divided by 156190995, which makes 0.00007586. He prints 0,00008123. That is exactly what 15112 in place of 14112 would make.')
assert 'the 52 present values against 1.06 to the power: 47 are the power to four places' in RUN; has('47 of the 52 values are right to the last digit and five are one short in it')
hp = re.findall(r'(?m)^\s+\d+\s+[\d.]+ \|\s+([\d.]+) [-+][\d.]+ \|.*;\s+([\d.]+) [-+][\d.]+$', RUN); assert len(hp) == 15 and max(abs(float(a) - float(b)) for a, b in hp) <= 0.0011
has('reckoned with his own printed values for the pound, they come out the same to a thousandth')

# ---------- the annuities ----------
rows = re.findall(r'(?m)^\s+(\d+)\s+([\d.]+) \|\s+([\d.]+) ([-+][\d.]+) \|', RUN); assert len(rows) == 15
A = {int(a): (float(h), float(p), -float(d)) for a, h, p, d in rows}          # his print, the plain sum, his less the plain sum
assert (A[1][0], A[10][0], A[5][0], A[15][0], A[35][0], A[70][0]) == (10.28, 13.44, 13.40, 13.33, 11.12, 5.32) and round(A[1][1], 2) == 10.28 and round(A[10][1], 2) == 13.44
has('his table gives his printed price to the last digit at ages 1 and 10: 10.28 and 13.44 years\' purchase'); has('a buyer of ten has 653 chances in 661 of drawing the first year\'s payment')
assert all(abs(A[x][2]) <= 0.02 for x in (20, 25, 30, 35)); has('At ages 20 to 35 his prices are within two hundredths of the table\'s.')
vr = re.findall(r'(?m)^\s+(\d+)\s+[\d.]+ \|[^|]*\|[^|]*\|\s+([\d.]+) [-+][\d.]+;\s+([\d.]+) [-+][\d.]+;', RUN); V_ = {int(a): (float(d), float(n)) for a, d, n in vr}
assert abs(V_[1][0] - 10.28) > 0.9 and abs(V_[10][0] - 13.44) > 0.9 and abs(V_[1][1] - 10.28) > 1.0 and abs(V_[10][1] - 13.44) > 0.015 and re.search(r'interest at 5 in the hundred\s+15\.343', L1)
has('Other readings of it that I tried (a payment at the start of each year, another rate of interest, a row of the table a year off) spoil the two prices that fit exactly.')
near(A[5][1], 13.01, 0.005); near(A[5][2], 0.39, 0.005); near(100 * A[5][2] / A[5][1], 3.0, 0.05); near(A[15][1], 13.18, 0.005)
has('For a child of five he prints 13.40. The table gives 13.01, so his price is 0.39 above his own table, 3 in the hundred. For a youth of fifteen he prints 13.33. The table gives 13.18.')
has('he prints 13.40 and 13.33 where his table gives 13.01 and 13.18')
over = re.search(r'age 1 from his 13\.44 at 10, passing over 5: [\d.]+ \(his 10\.28: ([-+][\d.]+)\); age 10 from his 12\.78 at 20, passing over 15: [\d.]+ \(his 13\.44: ([-+][\d.]+)\)', L2).groups()
assert abs(float(over[0])) <= 0.0055 and abs(float(over[1])) <= 0.01; has('his price at one comes out as he prints it to half a hundredth; and his price at ten, reckoned from his price at twenty and leaving fifteen out, to a hundredth')
assert re.search(r'the whole divided by the living of age 6 in place of 5\s+13\.410\s+\(\+0\.010\)', L1) and re.search(r'the whole divided by the living of age 16 in place of 15\s+13\.308\s+\(-0\.022\)', L1)
assert 'a print with one figure changed that is nearest the plain sum: 13.00 (-0.007 from it)' in L1 and '%.2f' % A[5][1] == '13.01'; has('13,40 is one digit from 13,00, where the table would print 13,01.')
has('near, though not within his rounding of, what comes of dividing by the wrong row of the table, the next age\'s')
assert 'N6: PLAIN at age 36: 11.021' in RUN; has('(13.01 at five, 13.44 at ten)'); has('(11.02)')

# ---------- where the table stops ----------
near(A[40][2], 0.04, 0.005); near(A[70][2], 0.35, 0.005); near(A[70][1], 4.97, 0.005); has('by 0.04 at forty, rising to 0.35 at seventy, where he prints 5.32 and my sum over his table gives 4.97')
law = re.search(r'3\. LAWFUL ROWS OF HIS 107 PERSONS \(never rising, none above 20, ages 85 to 100\): the greatest value at 70 ([\d.]+) .*?; the least ([\d.]+) .*?; his print 5\.32 is ([\d.]+) to ([\d.]+) above', L2).groups()
near(float(law[0]), 5.24, 0.005); near(float(law[2]), 0.08, 0.005); assert 'the fewest persons after 84 that reach 5.32 in such a row: 143' in L2 and abs(143 / 107 - 4 / 3) < 0.01
has('the price at seventy comes to 5.24 at the most. He prints 5.32. To reach 5.32 takes 143 persons after 84 at the least, a third more than his total has.'); has('in another place he supposes every life ended by a hundred')
assert 'when we suppose the elder Life of Forty certainly to be expired' in SC and 'the single youngest Life' in SC and 'supposes every life ended at a hundred' in CK
MOST = dict(zip(PL['ages'], PL['most'])); near(MOST[70], 0.08, 0.005); near(MOST[40], 0.03, 0.005); assert PL['row'] == [20, 20, 20, 20, 20, 7] and all(MOST[a] < MOST[b] + 0.002 for a, b in zip((40, 45, 50, 55, 60, 65), (45, 50, 55, 60, 65, 70)))
has('So at seventy his price is at least 0.08 above what his own table and total allow, and at forty 0.03; between, the excess grows steadily (the orange marks).')
m35 = re.search(r'4\. THE VALUE AT 35: from his 10\.57 at 40 it would be ([\d.]+) \(he prints 11\.12: ([-+][\d.]+);', L2).groups(); near(float(m35[1]), -0.04, 0.005); near(A[35][1], 11.13, 0.005); assert abs(A[35][2]) < 0.013
has('At thirty-five he prints 11.12, almost exactly the table\'s 11.13, and 0.04 less than his own price at forty would make it.')
has('above anything the 107 very old people in his own total could account for')

# ---------- what is known ----------
assert 'some eighteenth century annuity tables have been recalculated to try to discover the author\'s intentions and mistakes, if any.' in HPM and 'DAVID BELLHOUSE' in HPM and 'Eighteenth Century English Life Annuities' in HPM and 'Neither read.' in PRIOR
has('such tables "have been recalculated to try to discover the author\'s intentions and mistakes, if any"'); has('I do not claim it.'); has('Nor do I claim that any of it is new.')
assert 'which is missing in his paper' in PRIOR and '2011' in PRIOR; has('published a paper on this very table in 2011 which, by its abstract, rebuilds the part of it for the oldest ages')

# ---------- the picture ----------
put('{{W1}}', int(PL['ha-annuity'][0] / 2.5)); put('{{H1}}', int(PL['ha-annuity'][1] / 2.5))
assert PL['ages'] == sorted(A) and all(abs(PL['plain'][i] - A[x][2]) < 1e-9 for i, x in enumerate(PL['ages'])) and abs(MOST[5] - 0.392) < 0.001 and abs(MOST[15] - 0.146) < 0.001 and all(abs(MOST[x] - A[x][2]) < 0.012 for x in (1, 5, 10, 15, 20, 25, 30, 35))
has('a spike of 0.39 at age 5 and of 0.15 at age 15, then a steady rise from 0.04 at age 40 to 0.35 at age 70'); has('from age 40 a slower rise, from 0.03 to 0.08 at age 70'); has('From 40 on, his prices stay above even the orange marks.'); assert all(MOST[x] > 0.025 for x in (40, 45, 50, 55, 60, 65, 70))

# ---------- the folds ----------
ask = dict((int(a), float(v)) for a, v in re.findall(r'(?m)^\s+age\s+(\d+):\s+([-\d.]+)\s+\(', L2)); near(ask[70], 50.2, 0.05); near(ask[40], 113.1, 0.05); assert 'ages 1 and 10 are his print to the last place only for T up to 58.9' in L2
CK4 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-114.md')))); assert re.search(r'(?m)^FINISH \d', rd(H('~/night/check/check-self-114.md')))
YORK = html.unescape(re.sub(r'<[^>]+>', ' ', rd(S + 'lit/prior/york.htm'))); yt = YORK[YORK.index('Years Purchase'):]; yt = yt[:yt.index('\\end{tabular}')].replace('\\z', ''); yp = {int(a): float(v.replace(',', '.')) for a, v in re.findall(r'(\d+)\s*&\s*(\d+,\d\d)', yt)}
assert all(yp.get(x) == A[x][0] for x in A), [(x, yp.get(x), A[x][0]) for x in A if yp.get(x) != A[x][0]]
put('{{FOLD_FIGURES}}',
    '<p><b>His prices and the table\'s</b> (years\' purchase at six in the hundred a year; the table\'s by his own rule over the ages to 84, nothing after). ' + '; '.join('age %d: his %.2f, the table %.3f' % (x, A[x][0], A[x][1]) for x in sorted(A)) + '.</p>\n'
    '<p><b>The two that stand far out.</b> Each price can be reckoned from the next printed price and the years between. Age 1 from his price at 10, leaving 5 out, comes within 0.005 of his print; age 10 from his price at 20, leaving 15 out, within 0.009. From their own next neighbours, the prices at 5 and 15 are 0.39 and 0.14 above. I tried twelve plain readings of how 13.40 and 13.33 might have come about. The nearest that has no free choice in it: the whole sum divided by the living of the next age, which gives 13.410 and 13.308. One year\'s term counted twice gives both to the last digit (the 13th year at age 5, the 26th at 15), but with a free choice of the year some year will fit almost any figure. None is shown.</p>\n'
    '<p><b>The price at 35.</b> The table gives 11.132; he prints 11.12, as near the table as any of his prices from 20 up. It is out of line only with his own run: from his price at 40 it would be 11.162, and his price at 30 follows from his price at 40 (within 0.005) and not from the printed 11.12.</p>\n'
    '<p><b>The end of the table.</b> Whatever the numbers of the living after 84, they act on every price through one number, their discounted sum. His price at 70 asks 50.2 of it; his price at 65, 55.4; at 60, 60.7; at 55, 65.5; at 50, 82.1; at 45, 94.6; at 40, 113.1; and his prices at 1 and 10 are right to the last digit only if it is no more than 58.9. So no one end of the table gives all his prices. The 107 persons of his total, set in a row that never rises, starts no higher than 20 and ends by a hundred, give between 5.180 and 5.244 at 70. The fewest that reach 5.32 in a row that never rises and starts no higher than 20: 143. (A row falling evenly from 20 to none at 103, which holds 180 persons, brings his eleven prices from 20 to 70 within 0.04 of the table; a first draft of this page drew it in the chart, and both readers objected that it showed a supposition the page does not hold: more old people than his total, living past the hundred years at which he ends every life.)</p>\n'
    '<p><b>His table of the dead</b> (his p. 599) lists the yearly deaths at some ages and between them. As the checker reads it in its second report, it has one death a year from 85 to 91 and no figure for the ages 92 to 97: about 40 persons alive after 84 if none died at those ages, about 104 if one a year did. Neither is the 143 that 5.32 needs. (The checker\'s first report had read that table otherwise and given 109 to 119; it withdrew that.) I have not typed that table myself.</p>\n'
    '<p><b>The small things.</b> The odds at 50: 335 living at 51 against 11 dead in the year, 30.5 to 1; the table gives 38.7 at 45 and 37.7 at 46. The example for three lives: 661 x 531 x 445 = 156190995 as he prints; the numbers of the dead on all six lines are the table\'s; by the factors he prints on each line, the results of the first, second and fourth lines are right to the last digit, the fifth and sixth are 2 and 1 off in it (by the exact value of the pound the fifth is right and the sixth 4 off, so he may have carried more places than he printed), and the third is 0,00008123 for 0.00007586. The pound\'s worth: the five values that are one short (after 7, 21, 29, 45 and 80 years) are all powers of 1.06 with a 5 in the fifth place; of ten such he rounds five up and not these five; the other 42 are rounded rightly.</p>\n'
    '<p><b>What else comes out as printed.</b> 6193 and 5869 in five years are 1238.6 and 1173.8 a year (he: 1238 and 1174); 1238 less 348 is 890, less 198 is 692, the table\'s number at age 7. The logarithm he uses, 9,974694. An annuity certain for 90 years, 16,58.</p>\n'
    '<p><b>His second paper</b> (pp. 654 to 656 of the same volume; I read it only after this page had been through its readers). Two more figures from the table, which come out: "the one half of those that are born are dead in Seventeen years time, 1238 being in that time reduced to 616" (the table has 616 at age 17); and "nearly 15000 Persons above 16 and under 45" (the ages 17 to 44 hold 14,590; 17 to 45, 14,987). On the shortening of the work he writes that "all that can be done to expedite it, is by Tables of Logarithms ready computed, to exhibit the Rationes of N to Y in each single Life, for every third, fourth or fifth Year of Age, as occasion shall require", and promises such a table. I tried eighteen plain forms of a reckoning by every third, fourth or fifth year (the years between filled in by straight lines or by equal ratios; three ways of ending at 84): none brings more than 2 of his eleven prices from 20 to 70 within his rounding. He also asks there that the bills be continued, so that "the casual Irregularities and apparent Discordance" in his table of the dead may be settled.</p>')
assert 'the table has 616 at age 17' in L3 and 'persons above 16 and under 45 (ages 17 to 44): 14590' in L3 and sum(T[a] for a in range(17, 46)) == 14987 and 'the casual Irregularities and apparent Discordance in the Table, p. 599' in SC
assert 'year 5: 0.00031071 (he 0.00031071); year 6: 0.00051047 (he 0.00051051)' in L2 and 'the other 42: as the power rounded to four places in 42' in L2 and 'A = 103: 180.0 persons; 5.358' in L1
assert '0.7473 x 64944 / 156190995 = 0.00031073 (he: 0.00031071)' in RUN and '0.7050 x 113100 / 156190995 = 0.00051050 (he: 0.00051051)' in RUN and '6193 born and 5869 buried in five years: 1238.6 and 1173.8 a year' in RUN
assert 'p. 603: the logarithm\'s complement: 10 - log10(1.06) = 9.974694 (he: 9,974694)' in RUN and 'an annuity certain for 90 years: 16.5787 (he: 16,58)' in RUN and '1238 less 348 = 890 (he: 890); 890 less 198 = 692 (he: 692)' in RUN
for x, v in ((65, 55.4), (60, 60.7), (55, 65.5), (50, 82.1), (45, 94.6)): near(ask[x], v, 0.05)
near(float(law[1]), 5.180, 0.0005); near(float(over[0]), 0.005, 0.0005); near(abs(float(over[1])), 0.009, 0.0005); near(float(m35[0]), 11.162, 0.0005); near(A[35][1], 11.132, 0.0005)
assert 'age  5: from his 13.44 at 10: 13.005; his print 13.40; his less this +0.395' in L1 and 'age 15: from his 12.78 at 20: 13.190; his print 13.33; his less this +0.140' in L1 and 'passing over 35: 11.725 (-0.005)' in L2
assert 'the 13th year at age 5 gives 13.397, the 26th at age 15 gives 13.334' in CK
for q in ('one death a year from 85 to 91 and no figure at all for the ages 92 to 97', 'about 40 persons after 84 if none died at those ages and about 104 if one a year did', '107 single persons strung out to 191 give 5.018'): assert q in CK4, q
put('{{FOLD_KNOWN}}',
    '<p><b>What I searched.</b> Six searches of the web, before and after the run, for any account of errors in Halley\'s annuity prices, of the ages after 84, of "38 to 1" or of the example for three lives. They found none. A transcription of the paper at the University of York has the same fifteen prices as my typing; it marks two misprinted letters in the passage on three lives and none of these figures.</p>\n'
    '<p><b>What I have not read.</b> D. R. Bellhouse, "A new look at Halley\'s life table" (<i>Journal of the Royal Statistical Society A</i>, 2011): by its abstract, as a search of the web quotes it, it finds that Halley "tended to round his numbers and to massage his data", and rebuilds his "lifetime distribution at higher ages, which is missing in his paper". His book of 2017 has a chapter on the table. In the abstracts of a meeting of 2007, which I did read, his talk "Eighteenth Century English Life Annuities" says that the first life annuity evaluation in England was Halley\'s, and that "some eighteenth century annuity tables have been recalculated to try to discover the author\'s intentions and mistakes, if any." Hald\'s history of probability and statistics and the journal of the actuaries I have not read either. So everything on this page about the prices may be in print already, and better.</p>\n'
    '<p><b>Not the first to price annuities by age.</b> Halley himself says the valuation had "hitherto ... been only done by an imaginary Valuation". By one of the searches\' account, annuity values had been reckoned in 1671 by Johan de Witt; I have not read him.</p>')
assert 'The first life annuity evaluation in England was done by Edmund Halley in 1693' in HPM and 'tended to round his numbers and to massage his data' in PRIOR
put('{{CHECKED}}', 'A second copy of the same AI model, working without the text of my notes, typed the table and the prices for itself from the scan before opening my typing (the two agree in every figure), made my sums again by a program of its own, and attacked my first account of the prices, the third part of which did not stand as I had worded it. It was wrong once itself, about Halley\'s table of the dead, and said so in its next report. A fresh copy of the model then read a draft of this page as a phone shows it. Before reckoning any of his prices I wrote down what I expected; of six expectations, four held.')
put('{{FOLD_CHECK}}',
    '<p><b>On the study</b> (report 113): "My typing of the table, the sums, the fifteen annuity values, the 52 present values and the six lines of the example, made from the scan before yours was opened, is yours in every figure, and I read 0,00008123 as you do." Of my first account: "Statements 1 and 2 stand. Statement 3 does not stand as worded." I had read the agreement of each price with the next as the mark of one reckoning carried down from the oldest age, "one chain, right in its links". The checker showed that "any right reckoning over one end of the table" shows the same agreement, and that it is not even kept: "five of the ten links from 65 down to 20 are off by more than rounding can make". It turned my sentence that his annuities hold more old people than his total into what arithmetic shows: "no one end of the table gives his eleven values". Of what is known it wrote that the unread paper "has to be read" before any page, or the matter told as unsearched; I could not read it, so the page claims nothing as new.</p>\n'
    '<p><b>On a draft of this page</b> (report 114): "The page\'s figures stand: all 172 are in my outputs or yours as the page gives them". Three things had to change. One was the checker\'s own doing: in report 113 it had read Halley\'s table of the dead as giving "109 to 119 persons after 84", I had put that on the page, and it found on a second look that the setting of the table it had chosen "is wrong". The second: my summary said his prices for the old were above the table "whatever is supposed about the ages where the table stops", and the chart of that draft itself showed a supposition under which they are met (180 persons living to 103). The third: I had counted the price at 35 as a third wrong price, where it is within about a hundredth of the table. And two things I had made too much of: the title called this "the first life table", and the summary said he "did a new thing". Two that failed of my six expectations: that twelve or more of the fifteen prices would come out within two hundredths (six did), and all within a tenth (ten did).</p>')
for q in ('My typing of the table, the sums, the fifteen annuity values, the 52 present values and the six lines of the example, made from the scan before yours was opened, is yours in every figure, and I read 0,00008123 as you do.', 'Statements 1 and 2 stand. Statement 3 does not stand as worded.',
          'five of the ten links from 65 down to 20 are off by more than rounding can make', 'has to be read'): assert q in CK, q
assert 'ANY right reckoning over one end of the table' in CK and 'no one end of the table gives his eleven values' in CK and 'N1: within 0.02 by PLAIN: 6 of 15' in RUN and 'N2: within 0.10 by PLAIN: 10 of 15' in RUN and 'or tell statement 3 as unsearched' in CK
for q in ('The page\'s figures stand: all 172 are in my outputs or yours as the page gives them', 'is wrong', '109 to 119 persons after 84'): assert q in CK4, q
put('{{FOLD_FILES}}',
    '<p><b>Source.</b> E. Halley, "An Estimate of the Degrees of the Mortality of Mankind, drawn from curious Tables of the Births and Funerals at the City of Breslaw; with an Attempt to ascertain the Price of Annuities upon Lives", <i>Philosophical Transactions</i> 17 (1693), pp. 596-610, and his "Some further Considerations on the Breslaw Bills of Mortality", pp. 654-656 of the same volume; both read whole in scans at archive.org. The scans and the pictures cut from them are not copied here.</p>\n'
    '<p><b>Files.</b> In <a href="files/halley/">files/halley/</a>: the sheet with my expectations as sealed; the typed table, prices, pound\'s worth and example; the program and its outputs (the sealed run, three sets of looks made afterwards); my first account and the account as mended; the passages as I read them on the scan; the record of the searches; the checker\'s reports 113 and 114; the builder of this page and its picture\'s program.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP): put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>')
story = s[s.index('<h1'):s.index('<h2>How it was checked</h2>')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/halley.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-23', '2026-12-24'), 'the page\'s date'
    shutil.copy(P + 'img/ha-annuity.png', H('~/site/img/ha-annuity.png'))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
