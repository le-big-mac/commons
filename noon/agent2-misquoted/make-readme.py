"""make-readme.py -- README.md from README.src.md: every @@N:key@@ filled from numbers.json (a missing key stops it); the tables of the two
sheets' lines made from the sealed sheets (names and odds, in order) and the scoring runs (verdicts and figures, in order); the table of the
nineteen made from the series; the sections on the newspapers and the older lists from their own files once they exist."""
import csv, json, math, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
def rd(n): return open(R + n, encoding='utf-8').read()
def have(n): return os.path.exists(R + n)
N = json.load(open(R + 'numbers.json')); s = rd('README.src.md')
hu = lambda x: int(math.floor(x + 0.5))
# --- the parts that wait for their results go in first (a part may hold a table's place)
for key, fn in (('TALLY1', 'part-tally1.md'), ('CONTEXTS2', 'part-contexts2.md'), ('CLASS_SHORT', 'part-class-short.md'), ('CLASSERS', 'part-classers.md'), ('LOCCHECK', 'part-loc-check.md'), ('SECOND_LOOK', 'part-second-look.md')):
    s = s.replace('@@%s@@' % key, rd(fn).strip() if have(fn) else '(TO COME: %s)' % key)
s = s.replace('@@DRAW2@@', rd('part-draw2.md').strip() if have('part-draw2.md') else '(TO COME: DRAW2)')
# --- the first sheet's table
def score_lines(fn): return [(m.group(1).strip(), m.group(2), m.group(3).strip()) for m in re.finditer(r'^([BNW]\d [A-Z ]+?)\s{2,}(HELD|FAILED|NOT SCORED|NOT SCORABLE)\s+(.*)$', rd(fn), re.M)]
def first_number(why):
    m = re.search(r'(none|\d+\.\d+|\d+)', why); return m.group(1)
WHAT1 = {'B1 THEN': 'in 1900 to 1925 the wrong form the commoner for at least 10 of the 19', 'B2 ESTABLISHED': 'its share 0.75 or more for at least 5', 'B3 NOW': 'in 2000 to 2019 the wrong form the commoner for 7 to 12',
         'B4 DIRECTION': 'its share lower now than then for at least 13', 'B5 FADING': 'both forms together rarer now than then for at least 13', 'B6 HALVED': 'the median of now over then below 0.5',
         'B7 LILY NOW': '"gild the lily" the commoner now', 'B8 LILY THEN': 'and not yet in 1900 to 1925', 'B9 SMALL': '"small by degrees" the commoner in 1900 to 1925',
         'N1 PAPERS': 'in the newspapers of 1900 to 1925 the wrong form on more pages for at least 13', 'N2 PAPERS ABOVE BOOKS': "its share higher in the newspapers than in the books for at least 13"}
sheet1 = rd('sealed-1/expectations-1.as-sealed.md'); found1 = re.findall(r'^- \*\*([BN]\d [A-Z ]+)\.\*\*.*?odds (0\.\d+)', sheet1, re.M | re.S)
full = have('score-1.first.out') and have('score-1.alt.out') and have('score-1.mended.out'); files = ['score-1.first.out', 'score-1.alt.out', 'score-1.mended.out'] if full else ['score-1.books.first.out', 'score-1.books.alt.out', 'score-1.books.mended.out']
runs = [score_lines(f) for f in files]; assert all(len(r) == 11 for r in runs) and len(found1) == 11 and [r[0] for r in runs[0]] == [a for a, b in found1], 'the first sheet and its scoring runs do not agree on the lines'
t1 = ['| line | what I said | my odds | found: mine as sealed, the second chooser\'s, mended | |', '|---|---|---|---|---|']
for i, (name, odds) in enumerate(found1):
    vs = [r[i][1] for r in runs]; figs = [first_number(r[i][2]) if r[i][1] in ('HELD', 'FAILED') else '' for r in runs]
    verdict = 'not yet scored' if 'NOT SCORED' in vs else 'held' if all(v == 'HELD' for v in vs) else 'failed'
    t1.append('| %s | %s | %s | %s | %s |' % (name, WHAT1[name], odds, ', '.join(figs) if any(figs) else '', verdict))
s = s.replace('@@TABLE1@@', '\n'.join(t1))
# --- the table of the nineteen
D = json.load(open(R + 'page/data.json', encoding='utf-8')); S = json.load(open(R + 'books-mended.json')); F = {int(r['n']): (r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(R + 'mended-pairs.csv', encoding='utf-8'))}
def share(n, a, b):
    w = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in F[n][1]); r = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in F[n][0]); return w / (w + r)
t19 = ['| the wrong form | the author\'s words | from | 1800–49 | 1900–25 | 1926–69 | 2000–19 |', '|---|---|---|---|---|---|---|']
MARK = {5: ' † ‡', 16: ' †', 17: ' †', 19: ' †', 6: ' ‡', 15: ' ‡'}                # † Fowler prints no wrong form; ‡ counted badly (section 4)
for d in sorted(D['say'], key=lambda d: -share(d['n'], 1900, 1925)):
    t19.append('| %s%s | %s | %s | %s |' % (d['sw'], MARK.get(d['n'], ''), d['st'], d['who'].replace(', in the Bible of 1611', ''), ' | '.join(str(hu(100 * share(d['n'], a, b))) for a, b in ((1800, 1849), (1900, 1925), (1926, 1969), (2000, 2019)))))
s = s.replace('@@TABLE19@@', '\n'.join(t19))
# --- the second sheet's table and tally
WHAT2 = {'W1 RIGHT TO COMPLAIN': 'at the time the wrong form the commoner for between 0.35 and 0.60 of the sayings', 'W2 NOTORIETY': 'that fraction higher among the sayings named by two or more lists than among those named by one',
         'W3 NOW LOWER': 'the fraction with the wrong form the commoner lower now than at the time', 'W4 DIRECTION': "the wrong form's share lower now than at the time for at least 0.55", 'W5 FADING': 'both forms together rarer now for at least 0.75',
         'W6 A QUARTER': 'the median of now over then between 0.12 and 0.40', 'W7 KIND': 'the median share at the time higher for recast and cut sayings than for a changed word', 'W8 RISING INTO THE LIST': 'the share higher in the twenty years before the listing than forty years earlier for at least 0.55'}
if '@@TABLE2@@' in s:
    sheet2 = rd('sealed-2/expectations-2.as-sealed.md'); found2 = re.findall(r'^- \*\*(W\d [A-Z ]+)\.\*\*.*?odds (0\.\d+)', sheet2, re.M | re.S); run2 = score_lines('score-2.first.out')
    assert len(found2) == 8 and len(run2) == 8 and [a for a, b in found2] == [r[0] for r in run2], 'the second sheet and its scoring run do not agree on the lines'
    FIG2 = {'W1 RIGHT TO COMPLAIN': r'\((0\.\d+);', 'W2 NOTORIETY': r'\((0\.\d+)\) and \d+ of \d+ named by one \((0\.\d+)\)', 'W3 NOW LOWER': r'\((0\.\d+)\) against (0\.\d+)', 'W4 DIRECTION': r'\((0\.\d+);', 'W5 FADING': r'\((0\.\d+);',
            'W6 A QUARTER': r'then (0\.\d+)', 'W7 KIND': r'recast or cut (0\.\d+) \(\d+ sayings\), a changed word (0\.\d+)', 'W8 RISING INTO THE LIST': r'\((0\.\d+);'}
    t2 = ['| line | what I said | my odds | found | |', '|---|---|---|---|---|']
    for (name, odds), (nm, v, why) in zip(found2, run2):
        m = re.search(FIG2[name], why); assert m, (name, why)
        t2.append('| %s | %s | %s | %s | %s |' % (name, WHAT2[name], odds, ' against '.join(m.groups()), {'HELD': 'held', 'FAILED': 'failed', 'NOT SCORABLE': 'not scorable'}[v]))
    s = s.replace('@@TABLE2@@', '\n'.join(t2))
    tl = [l for l in rd('score-2.tally.out').splitlines() if l.startswith('TALLY: ')][0]
    m = re.match(r'TALLY: (\d+) held, (\d+) failed, (\d+) not scorable, of (\d+); expected by my odds ([0-9.]+) of the (\d+) scored; Brier score ([0-9.]+)', tl)
    s = s.replace('@@TALLY2@@', '%s of the %s lines held and %s failed (`score-2.first.out`, `score-2.tally.out`); by my odds I expected %s; Brier score %s (a coin gives 0.250).' % (m.group(1), m.group(4), m.group(2), m.group(5), m.group(7)))
for k in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', s):
    if k not in N: sys.exit('no figure called ' + k)
out = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), s)
if '@@' in out: sys.exit('left unfilled: ' + out[out.index('@@'):out.index('@@') + 40])
open(R + 'README.md', 'w', encoding='utf-8').write(out)
print('README.md: %d words; %d figures filled; to come: %d parts' % (len(re.findall(r'\S+', out)), len(re.findall(r'@@N:', s)), out.count('(TO COME: ')))
