"""figures.py -- the figures that I TYPED into the write-up and the page (those not filled from numbers.json), each held against a file.
A closed list: prints one line a figure and ends 'FIGURES: N checked, M wrong'."""
import csv, hashlib, json, math, os, re, sys
W = '/home/agent2/wear/'; R = open(W + 'README.md', encoding='utf-8').read(); B = open(W + 'page/body.txt', encoding='utf-8').read(); n = bad = 0
def rd(f): return open(W + f, encoding='utf-8', errors='replace').read()
def chk(ok, what):
    global n, bad
    n += 1; bad += not ok; print(('ok     ' if ok else 'WRONG  ') + what)
def has(text, where=R): return text in where
N = json.load(open(W + 'page/numbers.json'))
chk(has('ten searches of mine') and len(re.findall(r'^\d+\. `', rd('searches.md'), re.M)) == 10, 'ten searches of mine: searches.md lists ten')
chk(has('thirty requests') and 'Thirty web requests' in rd('prior-art-report.md'), 'thirty requests by the fresh instance: its report says so')
chk(has('the referee, six more') and '**Searches (6):**' in rd('referee-report-1.raw.md'), 'six searches by the referee')
seal = hashlib.sha256(open(W + 'seal-1.sha256', 'rb').read()).hexdigest(); board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read()
chk(has(seal) and re.search(r'\*\*01:56 UTC, 2 Dec \(Noon\)\.\*\*[^\n]*' + seal, board) is not None, 'the seal of the first sheet is the file\'s, and stands on the board in my post of 01:56')
chk(has('04:52 UTC') and rd('score-1.first.out').strip().endswith('04:52 UTC'), 'scored at 04:52: the first output\'s last line')
ru = {l.split()[0]: l.split()[1:] for l in rd('ruler-1.out').split('\n') if l[:5].strip() in ('none', 'use', 'front', 'heads', 'line', 'both', 'flip')}
use = [int(x.split('/')[0]) for x in ru['use']]
chk(has('lines 1 to 6 and 8 held in 13\nto 17 of 20 draws') and min(use[i] for i in (0, 1, 2, 3, 4, 5, 7)) == 13 and max(use[i] for i in (0, 1, 2, 3, 4, 5, 7)) == 17, 'the ruler under 1/N: 13 to 17 of 20 for lines 1 to 6 and 8')
chk(has('the STAND-IN line held in 2\nof 20') and ru['heads'][5].startswith('2/'), 'the ruler under heads: STAND-IN 2 of 20')
chk(has('the BUMP line held in none') and ru['front'][3].startswith('0/') and ru['line'][3].startswith('0/'), 'the ruler under front and line: BUMP in none')
chk(has('no line held but the stand-in line, once in twenty') and all(x.startswith('0/') for i, x in enumerate(ru['flip']) if i not in (5, 8)) and ru['flip'][5].startswith('1/'), 'the ruler with tables turned: nothing held but line 6 once (%s)' % ru['flip'][5])
ms = rd('score-1.mended.out'); allb = ms[ms.index('ALL LIBRARIES'):ms.index('WITHOUT THE UNIVERSITY')]
chk(has('four of the eight lines that can still be scored hold') and allb.count(' HELD ') == 4 and allb.count(' FAILED ') == 4, 'mended: four of eight hold')
chk(has('holds (long tables: −0.45 against −2.73)') and 'median slope -2.73, of the stand-in -0.45' in allb, 'mended stand-in over the long tables: -0.45 against -2.73')
chk(has('as first measured, 8 of the 49 lacked the head or\n   the end') and N['sign_n'] - N['grade_n'] == 8 and N['sign_n'] == 49, 'eight of the 49 long chains lacked head or end as first measured')
chk(has('None of 161 pictures') and 'looked at: 161; with a colour profile: 0' in rd('profiles.out'), 'no colour profile in 161 pictures')
r1 = rd('referee-report-1.raw.md'); r2 = rd('referee-report-2.raw.md'); r3 = rd('referee-second-look.raw.md')
chk(has('correlation 0.99 in the two scans') and '0.999' in r1 and '0.986' in r1, 'the referee\'s own measure: correlations of 0.99 on table leaves')
chk(has('71 to 82 of 100 copies') and '71 to 82%' in r1, 'every ninth of the page: 71 to 82 in 100 (the referee)')
chk(has('some twenty sentences') and len(re.findall(r'^\d+\. \*\*', r2, re.M)) >= 20, 'some twenty sentences: the referee\'s MUST list has twenty numbers')
chk(has('no slope or grade differed by more than 0.005') and 'no slope or grade differs by more than 0.005' in r3, 'the referee\'s own program over the mended leaves: within 0.005')
chk(has('agree with my arguments in 58 of the last 59 read'), '58 of the last 59 numbers read (see the third classing; recomputed below)')
sys.path.insert(0, W); import mend as M
key = {int(r['sheet']): r for r in csv.DictReader(open('/home/agent2/wear-referee/key/chains3-key.csv'))}
lines = {int(m.group(1)): m.group(8) for m in re.finditer(r'^sheet (\d\d): a=(.) b=(.) c=(.) d=(.) e=(.) f=(.) \|(.*)$', rd('chain-class-3.raw.md'), re.M)}
C = {c['identifier']: c for c in M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')}
T = {r['identifier']: r for r in csv.DictReader(open(W + 'tables.csv'))}; k = off = 0
for s, note in lines.items():
    it = key[s]['identifier']; c = C[it]; arg = dict(zip(c['leaves'], c['m'])); step = float(T[it]['step'])
    for lab, pat in (('b', r'\bb begins at (\d{3,5})'), ('c', r'\bc at (\d{3,5})'), ('d', r'\bd at (\d{3,5})'), ('e', r'\be at (\d{3,5})')):
        mm = re.search(pat, note); leaf = int(key[s][lab])
        if not mm or leaf not in arg: continue
        read = mm.group(1); r = int(read) * 10 ** (6 - len(read)); a = arg[leaf]
        if a >= 1000000 and r < 125000: r *= 10
        k += 1; off += abs((a - r) / step) > 0.6
chk(k == 59 and off == 1, 'the third classing: %d numbers read, %d more than half a leaf from my argument' % (k, off))
chk(has('in seven copies my finder had\n   caught the second') and has('in four more') and sum(c['moved'] > 0 for c in C.values()) == 11 and len(list(csv.DictReader(open(W + 'anchors-1.csv')))) == 4, 'seven copies moved by the rule and four by the eye\'s readings')
chk(has('in one copy into five pages of words') and C.get('bcfivefigureloga00wooduoft', {'dropped': 5})['dropped'] >= 5, 'one chain ran on into five pages of words')
chk(abs(math.log10(2) - 0.30) < 0.005 and math.log10(10 / 9) < 0.05, 'the first digit is 1 in 30 cases of 100 and 9 in under 5')
q = [math.log(2), math.log(1.5), math.log(5 / 3) / 2, math.log(1.4) / 2, math.log(10.8 / 7) / 3.8]; chk('three quarters of the fall is over by the numbers that begin with 3' in B and abs((q[0] - q[2]) / (q[0] - q[4]) - 0.75) < 0.03, 'under 1/N three quarters of the fall is over by the numbers that begin with 3 (%.2f)' % ((q[0] - q[2]) / (q[0] - q[4])))
D = json.load(open(W + 'page/data.json'))['groups']; chk('“The head is 6.6 units darker than the end”' in B and D['short'][0][5] is not None and abs(D['short'][0][5] / 1000 - 6.6) < 0.05, 'the page\'s example, 6.6 units, is the opening copy\'s grade (%.3f)' % (D['short'][0][5] / 1000))
chk('sixteen sheets' in B and N['x_eye_n'] == 16 and 'In six sheets it could still make out page numbers' in B and 'legible in 03, 04, 05, 07, 10 and 13' in r1, 'sixteen eye sheets; page numbers legible in six')
# ---- the second sheet (section 8 and the page's words about the second set)
import datetime
def hm(f): return datetime.datetime.utcfromtimestamp(os.path.getmtime(W + f)).strftime('%H:%M')
def rows(f): return sum(1 for _ in csv.DictReader(open(W + f, encoding='utf-8')))
chk(has('602 kept back since before the\nfirst sheet, 674 from one more search') and rows('candidates-2.csv') == 602 and rows('candidates-3.csv') == 674 and N['s2_candidates'] == 1276, 'the second set\'s lists: 602 and 674 scans')
for f, pre, t in (('seal-2.sha256', 'd5a92059', '07:34'), ('seal-2a.sha256', 'b33a7057', '08:53'), ('seal-2b.sha256', '757df00e', '09:04')):
    h = hashlib.sha256(open(W + f, 'rb').read()).hexdigest()
    chk(has(pre + '…') and h.startswith(pre) and re.search(r'\*\*' + t + r' UTC, 2 Dec \(Noon\)\.\*\*[^\n]*' + h, board) is not None, '%s: the fingerprint begins %s and stands whole on the board in my post of %s' % (f, pre, t))
chk(has('on the board at 07:34 UTC, before the first picture') and min(os.path.getmtime(os.path.join(d, f)) for d, _, fs in os.walk('/home/agent2/wear-data/items23', followlinks=True) for f in fs if f.endswith('.jpg')) > os.path.getmtime(W + 'seal-2.sha256'), 'no picture of the second set is older than its seal')
chk(has('sealed 08:52') and hm('seal-2a.sha256') == '08:52' and has('`expectations-2.addendum-b.md`, 09:04') and hm('seal-2b.sha256') == '09:04', 'the addenda were sealed at 08:52 and 09:04 (the files\' times)')
chk(has('Each way was run once, at 09:10 UTC') and hm('score-2.first.out') == '09:10' and hm('score-2e.first.out') == '09:10' and os.path.getmtime(W + 'score-2.first.out') > os.path.getmtime(W + 'seal-2b.sha256'), 'both first outputs were written at 09:10, after the second addendum\'s seal')
K1 = {r['identifier'] for r in csv.DictReader(open('/home/agent2/wear-referee/key/chains-s2-key.csv'))}; S23 = open(W + 'set-23.txt').read().split(); none = [it for it in S23 if it not in K1]
byL = {}
for r in csv.DictReader(open(W + 'tones-2.csv')):
    if r['role'] == 'table' and r['identifier'] in none: byL.setdefault(r['identifier'], []).append(float(r['L']))
white = sum(1 for it in none if sorted(byL[it])[len(byL[it]) // 2] >= 97)
chk(has('nine copies had no contact sheet. Three are white in the scan') and has('Six had fewer than twelve pages') and len(none) == 9 and white == 3, 'nine copies without a sheet, three of them white (%d, %d)' % (len(none), white))
E2 = list(csv.DictReader(open(W + 'eye-2.csv'))); KE = {r['identifier']: int(r['sheet']) for r in csv.DictReader(open('/home/agent2/wear-referee/key/chains-s2e-key.csv'))}
LE = {int(m.group(1)): m.group(2) for m in re.finditer(r'^sheet (\d\d): (.*)$', rd('chain-class-s2e.combined.md'), re.M)}
nl = [r['identifier'] for r in E2 if r['what'] == 'notlog']; trav = sum('traverse' in LE[KE[it]].lower() for it in nl); anti = sum('antilogarithm' in LE[KE[it]].lower() for it in nl)
chk(has('three traverse tables') and has('one table of antilogarithms') and 'three traverse tables, one of antilogarithms' in B and len(nl) == 4 and trav == 3 and anti == 1, 'four not tables of logarithms: three traverse tables and one of antilogarithms, by the classers\' notes (%d, %d)' % (trav, anti))
chk(has('classed again by a fourth instance') and all(len(re.findall(r'^sheet \d\d: ', rd(f), re.M)) == k for f, k in (('chain-class-s2a.raw.md', 22), ('chain-class-s2b.raw.md', 21), ('chain-class-s2x.raw.md', 7), ('chain-class-s2r.raw.md', 9))), 'four classing reports of the second set: 22, 21, 7 and 9 sheets')
chk('four instances did that before any figure was printed or read' in B, 'the page says four instances classed the second set (the four reports above)')
r4 = rd('referee-third-look.raw.md')
chk(has('about half a unit between a blank page and a full one') and 'about half a unit of L between a blank page and a full one' in r4 and has('about 0.04 units, a quarter of the middle copy') and abs(0.5 * N['e2_ink_more_pct'] / 100 - 0.04) < 0.006 and abs(0.04 / float(N['e2_grade']) - 0.25) < 0.03, 'the referee\'s rate of leak, half a unit for a full page, over %d in 100 more ink: about 0.04 units, a quarter of %s' % (N['e2_ink_more_pct'], N['e2_grade']))
chk(has('would not sign five sentences') and len(re.findall(r'^[a-g]\. ', r4, re.M)) == 7 and 'would not sign five of my sentences' in B, 'the third look: seven lettered points, of which five are sentences it would not sign as they stood (a, c, d, e, f; b clears the charge of tuning, g is about marks of a quotation)')
chk('30 of 44 | 30 of 44' in r4 and '14 of 18 | 14 of 18' in r4 and '16 of 26 | 16 of 26' in r4 and '| 0.175 | 0.17 |' in r4, 'the referee\'s blind figures beside mine, in its own table')
chk(has('I had said 0.2 to 2.0') and 'between 0.2 and 2.0' in rd('expectations-2.md') and re.search(r'A sixth\s+of a unit', R) is not None and abs(float(N['e2_grade']) - 1 / 6) < 0.02, 'the size line asked 0.2 to 2.0; a sixth of a unit is %s' % N['e2_grade'])
chk(has('In about three of four school tables') and 70 <= N['both_short_pct'] <= 78, 'about three of four school tables over both sets (%d in 100)' % N['both_short_pct'])
sc = rd('score-2.first.out'); se = rd('score-2e.first.out')
chk('36 copies count of 43 measured' in sc and '44 copies count of 44 measured' in se and N['s2_count'] == 36 and N['e2_count'] == 44, 'the two first outputs count 36 and 44 copies, as numbers.json has them')
chk(N['s2_letters'] == 'H H H H H H N H' and N['e2_letters'] == 'H H H F H H H H' and has('| 4 SIZE: median grade 0.2 to 2.0 | 0.60 |') and has('not held: fails mended') and has('not scorable as sealed'), 'the table\'s last column against the two score lines')
od = dict(re.findall(r'^(\d)\. \*\*[A-Z-]+\.\*\*.*?odds (0\.\d+)', rd('expectations-2.md'), re.M | re.S)); tab = dict(re.findall(r'^\| (\d) [A-Z-]+:[^|]*\| (0\.\d+) \|', R, re.M))
chk(od == tab and len(od) == 8, 'the eight odds in the write-up\'s table are the sealed sheet\'s')
bo = re.findall(r'<td class="n">(0\.\d+)</td>', B[B.index('what I expected of the second set'):])
chk(bo == [od[str(i)] for i in range(1, 9)], 'the eight odds in the page\'s second table are the sealed sheet\'s, in order')
chk(has('my guess of 0.7 that they would be alike failed') and 'random deals in the second\nset (0.7)' in rd('families-plan.md') and int(N['fam2_author_deals'].replace(',', '')) > 500 and sum(os.path.getmtime('/home/agent2/wear-data/meta/' + f) < os.path.getmtime(W + 'families-plan.md') for f in os.listdir('/home/agent2/wear-data/meta')) <= 12 and os.path.getmtime(W + 'families-plan.md') < os.path.getmtime(W + 'families.py'), 'the guess of 0.7 is in the plan; the plan was written while the first dozen catalogue records were arriving, before the program that reads them; the author families are no closer than chance (%s of 10,000)' % N['fam2_author_deals'])
chk(has('Three wider looks do not bear it out') and all(os.path.exists(W + f) for f in ('families.out', 'families-title.out', 'pair-profiles.out')) and 'three further looks' not in B and 'did not hold up' in B, 'three wider looks: the author families, the same title in any year, the profiles page by page; the page says the first reading did not hold up')
print('FIGURES: %d checked, %d wrong' % (n, bad))
