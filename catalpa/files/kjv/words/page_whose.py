# Assembles whose.html from whose.src.html: the tables and the picture's alt text from the outputs; the readers' sentences; the reading time.
# Every figure of the story is tied to an output line by an assertion below.
#   page_whose.py [OUT]    without OUT it writes ~/site/whose.html and copies the picture to ~/site/img
import re, html, math, shutil, sys, os
B = '/home/agent1/kjv/words/page/'; R = '/home/agent1/kjv/words/'; s = open(B + 'whose.src.html', encoding='utf-8').read()
rd = lambda p: open(R + p, encoding='utf-8').read()
S, A1, A2, A3, A4, CAL, SH = rd('out/score_words.out'), rd('after/after_words.out'), rd('after/after2_words.out'), rd('after/after3_words.out'), rd('after/after4_words.out'), rd('out/calib.out'), rd('expectations-words.md')
C5, C6, C7 = (re.sub(r'\s+', ' ', open(f'/home/agent1/night/check/check-kjv-{k}.md', encoding='utf-8').read()) for k in (5, 6, 7)); VIS = re.sub(r'\s+', ' ', open('/home/agent1/visit-whose/report.md', encoding='utf-8').read())          # the checker's reports, line breaks levelled
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
def one(pat, text):
    m = re.search(pat, text, re.M); assert m, pat; return m.groups()
def cnt(share, n):
    """the count behind a share printed to three places"""
    k = round(float(share) * int(n)); assert abs(k / int(n) - float(share)) < 0.00051, (share, n); return k
pct = lambda share, n: round(100 * cnt(share, n) / int(n) + 1e-9)
def has(text, *subs):
    for q in subs: assert q in text, q
NAME = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Josh': 'Joshua', 'Judg': 'Judges', 'Ruth': 'Ruth', '1Sam': '1 Samuel', '2Sam': '2 Samuel', '1Kgs': '1 Kings', '2Kgs': '2 Kings',
        '1Chr': '1 Chronicles', '2Chr': '2 Chronicles', 'Ezra': 'Ezra', 'Neh': 'Nehemiah', 'Esth': 'Esther', 'Job': 'Job', 'Ps': 'Psalms', 'Prov': 'Proverbs', 'Eccl': 'Ecclesiastes', 'Song': 'Song of Solomon', 'Isa': 'Isaiah', 'Jer': 'Jeremiah',
        'Lam': 'Lamentations', 'Ezek': 'Ezekiel', 'Dan': 'Daniel', 'Hos': 'Hosea', 'Zech': 'Zechariah'}
# ---- the seventeen statements
E = {'M1': 'The step at the line of Westminster and Cambridge is larger than at every boundary inside a company (0.22)', 'M2': 'The step at the line of Cambridge and Oxford is larger than at every boundary inside a company (0.25)',
     'M3': 'p at the line of Westminster and Cambridge is 0.01 or less (0.65)', 'M4': 'p at the line of Cambridge and Oxford is 0.01 or less (0.65)', 'M5': 'The step at the older line (2 Chronicles | Ezra) is larger than at every boundary inside a company (0.20)',
     'M6': 'The Bishops\' Bible in the King James\'s place, on its own markers: the step at the line of Westminster and Cambridge is not among the three largest of the 17 (0.75)', 'M7': 'Geneva in the King James\'s place: likewise not among the three largest (0.75)',
     'M8': 'The King James\'s step at the line of Westminster and Cambridge, less the middle of its inside steps, is larger than the same for the Bishops\' (0.55)', 'M9': 'With the text of 1611, M1 and M3 come out as with the text of 1769 (0.80)',
     'M10': 'Without the 22 markers that have a word I had seen by company, M1 and M3 come out the same (0.80)', 'M11': 'Four or more of the 14 boundaries inside companies have p of 0.05 or less (0.85)',
     'G1': 'At the line of Westminster and Cambridge the King James goes with the Bishops\' oftener on Westminster\'s side (0.75)', 'G2': 'And p of that difference is 0.01 or less (0.50)',
     'G3': 'At the line of Cambridge and Oxford it goes with the Bishops\' oftener on Cambridge\'s side, with p of 0.01 or less (0.50)', 'G4': 'The difference at the line of Westminster and Cambridge is on Westminster\'s side and larger in size than at every boundary inside a company (0.35)',
     'G5': 'At the nearer scale, the same sign at the line of Westminster and Cambridge with p of 0.05 or less (0.45)', 'G6': 'At the older line the King James goes with the Bishops\' oftener in Chronicles than from Ezra on (0.60)'}
L = []; held = []
for k in E:
    v, body = one(rf'^{k}: (HELD|FAILED)\s+\((.*)\)\s*$', S); held.append(v == 'HELD'); L.append(f'<tr><td>{k}</td><td>{esc(E[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}</td></tr>')
    odds = re.search(r'\((0\.\d\d)\)$', E[k]).group(1); m = re.search(rf'\*\*{k}\.\*\*(.*?)\*\*({odds})\.\*\*', SH, re.S); assert m and '**' not in m.group(1), (k, odds)
assert sum(held) == 9 and [k for k, h in zip(E, held) if not h] == ['M1', 'M3', 'M8', 'G1', 'G2', 'G4', 'G5', 'G6'], held
# ---- every boundary, the King James, wide
def block(title, nxt): return S[S.index(title):S.index(nxt, S.index(title) + 10)]
ROW = r'^\s+(\S+) \| (\S+)\s+(inside \w|line \w\w|older line)\s+\d+\s+\d+\s+\d+\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.]+)\s+\|\s+([\d.]+) \(\s*(\d+)\)\s+([\d.]+) \(\s*(\d+)\)\s+([+-][\d.]+)\s+([\d.]+)$'
KJ = re.findall(ROW, block("THE KING JAMES (1769 text), held equal on the Bishops' and Geneva; wide", "THE KING JAMES (1769 text), held equal on the Bishops' and Geneva; near"), re.M); assert len(KJ) == 17
KIND = {'line WC': 'between Westminster and Cambridge', 'line CO': 'between Cambridge and Oxford', 'older line': 'the older line', 'inside W': 'inside Westminster', 'inside C': 'inside Cambridge', 'inside O': 'inside Oxford'}
bd = [f'<tr><td>{NAME[a]} | {NAME[b]}</td><td>{KIND[k]}</td><td class="n">{float(r):.1f}</td><td class="n">{p}</td><td class="n">{pct(s1, n1)} ({n1})</td><td class="n">{pct(s2, n2)} ({n2})</td></tr>' for a, b, k, st, r, p, s1, n1, s2, n2, d, gp in KJ]
row = {(a, b): (float(st), float(r), float(p), float(s1), int(n1), float(s2), int(n2)) for a, b, k, st, r, p, s1, n1, s2, n2, d, gp in KJ}; kinds = {(a, b): k for a, b, k, *_ in KJ}
wc, co, old = row[('2Kgs', '1Chr')], row[('Song', 'Isa')], row[('2Chr', 'Ezra')]
assert wc[1:3] == (1.24, 0.055) and wc[3:] == (0.5, 86, 0.53, 83) and co[1:3] == (2.63, 0.001) and co[3:] == (0.368, 133, 0.163, 233) and old[1] == 1.03
assert max(v[1] for v in row.values()) == co[1] and sum(1 for k, v in row.items() if kinds[k].startswith('inside') and v[0] > wc[0]) == 12 and sum(1 for k, v in row.items() if kinds[k].startswith('inside') and v[1] > wc[1]) == 10 and sum(1 for k, v in row.items() if kinds[k].startswith('inside') and v[2] <= 0.05) == 8
BI = {(a, b): (float(st), float(r), float(p)) for a, b, k, st, r, p, *_ in re.findall(ROW, block("THE BISHOPS' BIBLE IN THE KING JAMES'S PLACE (its own markers), held equal on Geneva and Coverdale; wide", "THE BISHOPS' BIBLE IN THE KING JAMES'S PLACE (its own markers), held equal on Geneva and Coverdale; near"), re.M)}
GE = {(a, b): (float(st), float(r), float(p)) for a, b, k, st, r, p, *_ in re.findall(ROW, block("GENEVA IN THE KING JAMES'S PLACE (its own markers), held equal on the Bishops' and Coverdale; wide", "GENEVA IN THE KING JAMES'S PLACE (its own markers), held equal on the Bishops' and Coverdale; near"), re.M)}
assert len(BI) == 17 and len(GE) == 17
ins = lambda T: max((v[1], k) for k, v in T.items() if kinds[k].startswith('inside')); assert ins(BI) == (2.49, ('Lam', 'Ezek')) and ins(GE) == (2.73, ('Gen', 'Exod')), (ins(BI), ins(GE))          # the older Bibles change as much inside companies
assert [round(BI[k][1], 1) for k in (('2Kgs', '1Chr'), ('2Chr', 'Ezra'), ('Song', 'Isa'))] == [1.0, 5.0, 1.8] and [round(GE[k][1], 1) for k in (('2Kgs', '1Chr'), ('2Chr', 'Ezra'), ('Song', 'Isa'))] == [1.5, 2.7, 1.4], (BI, GE)
assert sum(1 for k, v in BI.items() if kinds[k].startswith('inside') and v[2] <= 0.05) == 12 and sum(1 for k, v in GE.items() if kinds[k].startswith('inside') and v[2] <= 0.05) == 11          # by my shuffles; the checker's give 11 and 10
NEAR = re.findall(ROW, block("THE KING JAMES (1769 text), held equal on the Bishops' and Geneva; near", "the King James (1611 text)"), re.M); nr = {(a, b): (float(s1), int(n1), float(s2), int(n2)) for a, b, k, st, r, p, s1, n1, s2, n2, d, gp in NEAR}; assert nr[('Isa', 'Jer')] == (0.229, 105, 0.099, 141)
nrr = {(a, b): (float(r), k) for a, b, k, st, r, *_ in NEAR}; assert nrr[('Song', 'Isa')][0] == 2.28 and [(k, v) for k, v in nrr.items() if v[0] >= 2.28 and k != ('Song', 'Isa')] == [(('Jer', 'Lam'), (2.43, 'inside O'))]          # the nearer window
BIN = {(a, b): float(r) for a, b, k, st, r, *_ in re.findall(ROW, block("THE BISHOPS' BIBLE IN THE KING JAMES'S PLACE (its own markers), held equal on Geneva and Coverdale; near", "GENEVA IN THE KING JAMES'S PLACE"), re.M)}; assert BIN[('Song', 'Isa')] == 1.02
FAILED7 = ['M1', 'M3', 'M8', 'G1', 'G2', 'G4', 'G5']; assert all(not h for k, h in zip(E, held) if k in FAILED7)          # the seven statements that the Westminster line would stand out
has(S, 'M9: HELD', 'M10: HELD', 'M11: HELD  (inside boundaries with p of 0.05 or less, the King James: 8 of 14)', 'children / sons:  0.26 (351)  0.68 (215)', 'M3: FAILED  (p at the line of Westminster and Cambridge: 0.055)',
    'M7: HELD  (Geneva in the King James\'s place: the step at the line of Westminster and Cambridge +0.073')
# ---- the picture's counts (the stair) and the alt text: the rows of part 8 of after4_words.out (the same counts as after3_words.out, with ranges)
ST = [l.rstrip('\n').split('\t') for l in A4.split('\n') if l.count('\t') == 13 and l[:2] in ('W\t', 'C\t', 'O\t')]; assert len(ST) == 12
ST3 = [l.rstrip('\n').split('\t') for l in A3.split('\n') if l.count('\t') == 5]; assert [(r[0], r[1], r[2], r[3], r[10], r[11]) for r in ST] == [tuple(r) for r in ST3]
pc = lambda a, b: round(100 * int(a) / int(b) + 1e-9); rg = lambda a, b: f'{round(float(a))} to {round(float(b))}'
stair = [f'<tr><td>{nm}</td><td class="n">{g} of {n}</td><td class="n">{pc(g, n)} ({rg(lo, hi)})</td><td class="n">{gw} of {nw}</td><td class="n">{pc(gw, nw)}</td><td class="n">{ga} of {na}</td><td class="n">{pc(ga, na)} ({rg(alo, ahi)})</td></tr>' for co_, nm, g, n, lo, hi, big, nbig, gw, nw, ga, na, alo, ahi in ST]
NW = sum(int(r[3]) for r in ST); NA = sum(int(r[11]) for r in ST); assert NW == 1246 and NA == 3504
sh = {r[1]: (pc(r[2], r[3]), pc(r[10], r[11]), int(r[3])) for r in ST}; row8 = {r[1]: r for r in ST}
assert sh['1 and 2 Kings'][:2] == (51, 63) and sh['1 and 2 Chronicles'][:2] == (53, 33) and sh['Isaiah'][0] == 23 and sh['Jeremiah, Lamentations'][0] == 10 and sh['1 and 2 Samuel'][2] == 12
ee = row8['Ezra, Nehemiah, Esther']; assert (ee[3], ee[6], ee[7], ee[8], ee[9]) == ('160', 'children/sons', '138', '10', '22') and pc(ee[8], ee[9]) == 45
assert [r[1] for r in ST if int(r[3]) < 30 or 2 * int(r[7]) > int(r[3])] == ['1 and 2 Samuel', 'Ezra, Nehemiah, Esther'] and [r[1] for r in ST if int(r[11]) < 30] == ['Proverbs to Song']          # the hollow dots
has(A4, 'Verses in all 1246; of children/sons 306', 'in Ezra 2 and Nehemiah 7 together 97 of 138')
# the after-look by sets of books (part 6): kind of book against company
KROW = r'^\s+(.+?)\s+(\d+) of\s+(\d+) = [\d.]+\s+(\d+) of\s+(\d+) = [\d.]+\s+[+-][\d.]+\s+p ([\d.]+)\s+\(([+-]\d+) to ([+-]\d+)\)$'
k6 = A4[A4.index('6. KIND OF BOOK'):A4.index('7. THE WESTMINSTER LINE')]; ka = re.findall(KROW, k6[k6.index('all markers:'):k6.index('without children/sons:')], re.M); kw = re.findall(KROW, k6[k6.index('without children/sons:'):], re.M); assert len(ka) == 7 and len(kw) == 7 and [r[0] for r in ka] == [r[0] for r in kw]
KLAB = {"same company, other kind: Cambridge's histories | its poetry": "Cambridge's histories | its poetry (one company, two kinds)", "same kind, other company: Westminster's histories | Cambridge's": "Westminster's histories | Cambridge's (one kind, two companies)",
        'same kind, other company: Kings | Chronicles': 'Kings | Chronicles (one kind, two companies)', 'same company and kind: Joshua to Ruth | Samuel and Kings': 'Joshua to Ruth | Samuel and Kings (one company, one kind)',
        "same company: the law | Westminster's histories": "the law | Westminster's histories (one company)", "other company and kind: Cambridge's poetry | Oxford's books": "Cambridge's poetry | Oxford's books (two companies, two kinds)",
        'same company and kind: Isaiah | Jeremiah to Malachi': 'Isaiah | Jeremiah to Malachi (one company, one kind)'}
kind = [f'<tr><td>{esc(KLAB[a[0]])}</td><td class="n">{pc(a[1], a[2])} (of {a[2]}) and {pc(a[3], a[4])} (of {a[4]})</td><td class="n">{a[5]}</td><td class="n">{pc(b[1], b[2])} (of {b[2]}) and {pc(b[3], b[4])} (of {b[4]})</td><td class="n">{b[5]}</td></tr>' for a, b in zip(ka, kw)]
KA = {r[0]: r for r in ka}; KW = {r[0]: r for r in kw}; ch = KA["same company, other kind: Cambridge's histories | its poetry"]; cw = KW["same company, other kind: Cambridge's histories | its poetry"]; jr = KA['same company and kind: Joshua to Ruth | Samuel and Kings']
assert (pc(ch[1], ch[2]), pc(ch[3], ch[4]), ch[5]) == (64, 37, '0.110') and (pc(cw[1], cw[2]), pc(cw[3], cw[4])) == (56, 34) and (pc(jr[1], jr[2]), pc(jr[3], jr[4])) == (85, 51) and float(jr[5]) <= 0.01
wh = KA["same kind, other company: Westminster's histories | Cambridge's"]; lw = KA["same company: the law | Westminster's histories"]; po = KA["other company and kind: Cambridge's poetry | Oxford's books"]
assert (pc(wh[1], wh[2]), pc(wh[3], wh[4])) == (63, 64) and pc(lw[1], lw[2]) == 56 and (pc(po[1], po[2]), pc(po[3], po[4])) == (37, 13) and (po[3], po[4]) == ('49', '376')          # six in ten, a third, one in eight
has(A4, "the law and the histories (Genesis to Esther): all markers 391 of 645 = 0.606; without children/sons 228 of 370 = 0.616", "the poetry (Job to Song): all markers 83 of 225 = 0.369; without children/sons 72 of 209 = 0.344")
has(A4, 'all markers            43 of 86 = 0.500   44 of 83 = 0.530   -0.030   (-20 to +15)', 'the Psalms left out  verses 1254 and 2600; markers 44; 2.41 times chance, p 0.001')
# "And" at every boundary (part 1)
AROW = r'^\s+(\S+) \| (\S+)\s+(inside \w|line \w\w|older line)\s+(\d+) of\s+(\d+) = [\d.]+\s+(\d+) of\s+(\d+) = [\d.]+\s+([+-][\d.]+)\s+p ([\d.]+)\s+(.+)$'
AN = re.findall(AROW, A4[A4.index('1. "AND" AT EVERY BOUNDARY'):A4.index('inside companies: the reviser changes')], re.M); assert len(AN) == 17
ands = [f'<tr><td>{NAME[a]} | {NAME[b]}</td><td>{esc(rev.replace("reviser changes: ", "changes: ").replace("the same reviser ", "the same "))}</td><td class="n">{pc(g1, n1)} ({n1})</td><td class="n">{pc(g2, n2)} ({n2})</td><td class="n">{p}</td></tr>' for a, b, k, g1, n1, g2, n2, d, p, rev in AN]
an = {(a, b): (pc(g1, n1), pc(g2, n2), float(d), float(p), k, rev) for a, b, k, g1, n1, g2, n2, d, p, rev in AN}
assert an[('Num', 'Deut')][:2] == (84, 68) and an[('Job', 'Ps')][:2] == (41, 25) and an[('Lev', 'Num')][:2] == (84, 77) and an[('2Kgs', '1Chr')][:2] == (65, 33) and all(an[k][3] <= 0.05 for k in (('Num', 'Deut'), ('Job', 'Ps'), ('Lev', 'Num')))
assert an[('Num', 'Deut')][5].startswith('reviser changes') and an[('Job', 'Ps')][5].startswith('reviser changes') and an[('Lev', 'Num')][5].startswith('the same reviser') and an[('2Kgs', '1Chr')][5] == 'the same reviser (Sandys)'
big = max(abs(v[2]) for v in an.values() if v[4].startswith('inside')); assert big == 0.162 and 1.85 < an[('2Kgs', '1Chr')][2] / big < 2.0          # about twice the largest inside a company
ALT = ('A chart made after the test, with twelve rows, one for each stretch of books, in three groups by company. Each row has two dots on a scale from 0 to 100, each with a line for the range it could have: how often in a hundred the King James has the Bishops\' Bible\'s word in verses where the Bishops\' and Geneva differ. '
       'The blue dot is for one of a Hebrew word\'s two usual English words, the orange dot for the word And at the head of a verse. The words, then And: ' + '; '.join(f'{r[1]} {pc(r[2], r[3])} and {pc(r[10], r[11])}' for r in ST) + '. '
       'From Kings to Chronicles, where the Westminster company\'s books end and Cambridge\'s begin, the blue dot stays near 50 and the orange one falls from 63 to 33. The blue dots for Samuel and for Ezra to Esther are hollow and their lines very long. In the Oxford company\'s books both dots lie far to the left.')
# ---- the Bishops' Bible book by book
bis = []; bshare = {}
for m in re.finditer(r'^\s+(\S+)\s+[WCO]\s+(?:[\d.]+|nan) \(\s*\d+\)\s+([\d.]+) \(\s*(\d+)\)\s+(.+)$', A1[A1.index('1. BY BOOK'):A1.index('by stretch of books')], re.M):
    b, sv, n, rev = m.groups()
    if int(n) >= 15: bis.append(f'<tr><td>{NAME[b]}</td><td>{esc(rev)}</td><td class="n">{n}</td><td class="n">{pct(sv, n)}</td></tr>'); bshare[b] = pct(sv, n)
assert len(bis) >= 22 and [bshare[b] for b in ('Josh', 'Judg', 'Ruth', '1Sam', '2Sam', '1Kgs', '2Kgs', '1Chr', '2Chr')] == [88, 91, 88, 96, 97, 62, 83, 85, 64] and (bshare['Num'], bshare['Jer']) == (59, 5), bshare
has(A1, 'Chronicles                       0.530 (  83)      0.780 ( 264)', 'Ezra, Nehemiah, Esther           0.694 ( 160)      0.062 ( 146)')
# ---- And through the same sides; fury; the heaviest marker
has(A2, '2Kgs | 1Chr  (line WC   ): 0.646 of 469 on the first side, 0.334 of 290 on the second; +0.312, p 0.001', '2Sam | 1Kgs  (inside W  ): 0.660 of 624 on the first side, 0.629 of 240 on the second', 'Ruth | 1Sam  (inside W  ): 0.671 of 499 on the first side, 0.653 of 513',
    '2Chr | Ezra  (older line): 0.334 of 290 on the first side, 0.406 of 175', 'Job | Ps    (inside C  ): 0.411 of 158 on the first side, 0.254 of 71', 'Song | Isa   (line CO   ): 0.284 of 74 on the first side, 0.129 of 272',
    "Cambridge's books: fury in 0 of 25 verses", "Oxford's books: fury in 59 of 62 verses", 'the King James, 2Chr | Ezra: step +0.078, 1.02 times chance, p 0.365; without children/sons: step +0.036', 'Geneva in its place, 2Kgs | 1Chr: step +0.073, 1.52 times chance, p 0.004; without children/sons: step +0.008')
fo = re.findall(r'^\s+(\S+)\s+O\s+fury\s+(\d+)\s+wrath\s+(\d+)\s+\(of the fury verses: fury in the Bishops\' (\d+), in Geneva (\d+)\)', A2, re.M); assert sum(int(x[1]) for x in fo) == 59 and sum(int(x[3]) for x in fo) == 0 and sum(int(x[4]) for x in fo) == 1, fo
fc = re.findall(r'^\s+(\S+)\s+C\s+fury\s+(\d+)\s+wrath\s+(\d+)', A2, re.M); assert sum(int(x[1]) for x in fc) == 0 and sum(int(x[2]) for x in fc) == 25
has(A4, 'books with 20 such verses or more (22): where the reviser changes, the middle change 0.159 (11 places); where he does not 0.071 (10 places)', "Oxford's books: fury in 59 of the 62 verses with one of the two words; the Bishops' there: {'wrath': 38,", "Geneva: {'wrath': 52,",
    "Westminster's books: fury in 2 of the 8 verses", "Cambridge's books: fury in 0 of the 25 verses")
# ---- the dry runs and the checker's words
has(CAL, 'middle step +0.032; p of 0.01 or less in 14 of 20; larger than every inside step in 10')
has(C5, 'at Genesis | Exodus in 22 of 100', 'at 2 Kings | 1 Chronicles 5')
has(C6, 'The scoring is right', '1,344 cells', 'is 0.055 by your shuffles, 0.046 by mine, 0.058 and 0.060 by two more seeds', 'And\'s 0.63 against 0.33 in 0.90', 'a middle of 0.114 where the Bishops\'', 'reviser changes (11 places) and 0.131 where he does not', 'Coverdale in the King James\'s place has 8 of 14 by the mended measure, the Bishops\' 11, Geneva 10', 'but one: the Psalms, 0.41 of 49', 'book with 25 such verses or more')
has(C7, 'The figures are right but for five cells a unit out by rounding.', 'Two things must be mended before either page goes out, and both come from my sixth report, not from you.', 'is true of the one boundary I tried and false of two others', 'is one marker in the lists of names', 'mine, +0.022, drops the marker')
has(VIS, 'Not as it is.', 'says more than anything tested')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--LINES-->', '\n'.join(L)), ('<!--BOUNDS-->', '\n'.join(bd)), ('<!--STAIR-->', '\n'.join(stair)), ('<!--KIND-->', '\n'.join(kind)), ('<!--ANDS-->', '\n'.join(ands)), ('<!--BISHOPS-->', '\n'.join(bis)), ('<!--ALT-->', html.escape(ALT, quote=True)), ('<!--NWORDS-->', f'{NW:,}'), ('<!--NAND-->', f'{NA:,}'), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/whose.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(L)} statements, {len(bd)} boundaries, {len(stair)} stretches, {len(kind)} comparisons of sets, {len(ands)} boundaries for And, {len(bis)} books of the Bishops\'; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1: shutil.copy(B + 'img/kjv-keep.png', '/home/agent1/site/img/kjv-keep.png'); print('picture copied to the site folder')
