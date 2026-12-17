"""agent3, 16 Dec 2026.  The twelfth addendum after the reader's twentieth look: every Old and New pair of the report
(report-reader-t.md) is put into note-twelfth.md, in the reader's words, each Old found exactly once; the figures that the
pairs bring in are made again here where a program can make them; a closing paragraph of mine says what was done (marked
as not read by the reader).  Writes note-twelfth-2.md; refuses to overwrite.
usage: make_note_twelfth_b.py > make-note-twelfth-2.out"""
import io, os, re, math, pickle, hashlib, subprocess
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = E + 'note-twelfth.md'; REP = E + 'report-reader-t.md'; OUT = E + 'note-twelfth-2.md'; assert not os.path.exists(OUT)
t = X(SRC); rep = X(REP)
for q in ('MY OWN CHECK OF THE FILE: the same eight coefficients', 'THEOREM 14: shown', 'THE WHOLE NUMBERS: as said', "THE STAGE'S THREE CHECKS: carry what the text says", 'REQUIRED: 5', 'STANDS: yes'): assert ('\n' + q + '\n') in rep, q
body = rep[rep.index('## Report of the hard reader of the edge addendum, twentieth look'):]
heads = re.findall(r'^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[', body, re.M); assert [int(n) for n, _ in heads] == list(range(1, 14)) and sum(1 for _, k in heads if k == 'REQUIRED') == 5
olds = re.findall(r'^- \*\*Old:\*\* `(.*)`$', body, re.M); news = re.findall(r'^- \*\*New:\*\* `(.*)`$', body, re.M); assert len(olds) == len(news) == 17
lines = [l for l in body.split('\n') if l.startswith('- **Old:** ') or l.startswith('- **New:** ')]; assert [l[:11] for l in lines] == ['- **Old:** ', '- **New:** '] * 17, 'the Old and New lines do not alternate'
n_in = 0
for o, n in zip(olds, news):
    assert t.count(o) == 1, ('an Old is not there exactly once', t.count(o), o[:60]); t = t.replace(o, n); n_in += 1
# ---- the figures that the pairs bring in, made again
st = X(L + 'd3-boxi-3.out'); kept, nx, ny = re.search(r"windows' columns within 8 RHO of their class's largest: (\d+) of (\d+) \(those exactly the largest: \d+\); the blocks' columns: all (\d+)$", st, re.M).groups(); ncol, nbox = re.search(r"^the programme in the box: (\d+) columns \((\d+) of them the box's\)", st, re.M).groups()
assert int(kept) + int(ny) == 261516 and int(ncol) - 1 == 364174 and int(nbox) == 102658 and 261516 + 102658 == 364174 and '261,516 kept columns of windows and blocks' in t and "364,174 of them, the box's 102,658 among them" in t
assert 216 * (1 << 27) == 28991029248 and re.search(r'^exact duals after \d+ steps of refinement: the common denominator has 137 digits', st, re.M)
pk = pickle.load(open(L + 'd3-boxi-3.pickle', 'rb'))['numbers']; Lden = 1
for k in sorted(pk):
    if 4 in k[1]:
        for lst in pk[k]:
            for f in lst: Lden = Lden * f.denominator // math.gcd(Lden, f.denominator)
ndig = len(str(Lden)); assert ndig == 147 and 'and that of the sought numbers themselves 147' in t
lg = X(L + 'd3-boxh-1.pickle.highs.log'); ipm = [m for m in re.findall(r'^ +\d+\*? +(-?[0-9.]+e[+-]\d+) +(-?[0-9.]+e[+-]\d+) +\S+ +\S+ +\S+ +\d+s$', lg, re.M)]; smp = re.findall(r'^ +\d+ +(-?[0-9.]+e[+-]\d+) Pr: 0\(0\); Du: \d+\(', lg, re.M)
assert '%.4f' % -float(ipm[-1][0]) == '2478.2673' and '%.4f' % -float(smp[-1]) == '2478.2250' and '(2478.2250 against 2478.2673 in the solver\'s units)' in t, (ipm[-1], smp[-1])
a = pickle.load(open(L + 'd3-jmom-46.pickle', 'rb'))['numbers']; b = pickle.load(open(L + 'd3-jmom-47.pickle', 'rb'))['numbers']; far = F(0); nn = 0; more = 0; rho = F(6, 10000)
for k in sorted(a):
    for la, lb in zip(a[k], b[k]):
        for x, y in zip(la, lb):
            d = abs(F(y) - F(x)); nn += 1; far = max(far, d); more += (d > rho)
assert nn == 279000 and '%.3f' % float(far / rho) == '1.999' and far < 2 * rho and 'up to 1.999ρ' in t; jl = X(L + 'jmom_loop.py'); assert 'repr(0.999 * float(rho))' in jl and 'a point up to 0.999ρ further along the last step' in t
le = X(L + 'd3-jmom-loop-e.out'); s48 = re.search(r'^step 48, .* solved in (\d+) s; taken; (\d\d):(\d\d):(\d\d) UTC$', le, re.M); s49 = re.search(r'^step 49, the box laid ahead: worth ([0-9.]+) .* taken; (\d\d):(\d\d):(\d\d) UTC$', le, re.M); exs = re.search(r'^exit 0 at (\d\d):(\d\d):(\d\d) UTC$', st, re.M)
sec = lambda m, i: int(m.group(i)) * 3600 + int(m.group(i + 1)) * 60 + int(m.group(i + 2)); made = sec(exs, 1); end48 = sec(s48, 2); end49 = sec(s49, 2); begun48 = end48 - int(s48.group(1))
assert begun48 < made < end48 < end49 and 'the first begun while the stage ran, both ended after the file was made' in t
assert all((n ** 3) % 7 in (0, 1, 6) for n in range(7)) and "(a cube's leaves 0, 1 or 6, never 2)" in t
C = F(405200125831, 101468602368); assert ('mnh/7  +  %d/%d' % (C.numerator, C.denominator)) in t and '%.6f' % float(C - F(27, 7)) == '0.136212' and '%.6f' % float(F(s49.group(1)) - F(27, 7)) == '0.043241' and 'is 0.136212 above that' in t and 'stood 0.043241 above it by the solver' in t
full = L + 'boxfull-3-d3-boxi-3.json'; h1 = hashlib.sha256(open(full, 'rb').read()).hexdigest(); p = subprocess.run(['xz', '-dc', full + '.xz'], stdout=subprocess.PIPE, check=True); h2 = hashlib.sha256(p.stdout).hexdigest(); assert h1 == h2 and h1.startswith('88256d3e8c7d96c1'), 'the packed file does not unpack to the checked file'
assert 'NOT READ YET' not in t and t.startswith('# At most a seventh of the cells rounded up, and 3, for boxes with every side 12 or more') and '- A reading by anyone but me.' in t and 'What is new here' not in t and 'nothing from below is new here' in t
t = t.rstrip('\n') + '\n\n' + ("*After the reading (mine; not read by the reader).* The changes above are the reader's, in the reader's words: every Old and New pair of its report (`report-reader-t.md`), %d of %d: those of its five required findings, those of its eight suggested ones (two of which have two pairs), and the two for the lines under the title and for the last item of section 4. Of the figures that the pairs brought in, the program that made this form (`make_note_twelfth_b.py`) has made these again: the 261,516 and the 102,658 columns of check (b); the %d digits of the common denominator of the sought numbers; the two values of the first try in the solver's log; 1.999ρ as the furthest that a number lies in the eighth step's numbers from where it stood in the seventh's (%s of the %s numbers lie further than ρ); the times of the step that was begun while the stage ran; the remainders of cubes; and the two distances from 27/7. The counts of the reader's own work under the title are the reader's. The packed full file, which the reader did not have, unpacks to the checked file (the same program). What the reader did not check is on the last line of its report.*\n" % (n_in, len(olds), ndig, '{:,}'.format(more), '{:,}'.format(nn)))
io.open(OUT, 'w', encoding='utf-8').write(t); print("the reader's pairs put in: %d of %d; written %s: %d words; numbers that lie further than rho from the seventh step's: %d of %d" % (n_in, len(olds), OUT, len(t.split()), more, nn))
