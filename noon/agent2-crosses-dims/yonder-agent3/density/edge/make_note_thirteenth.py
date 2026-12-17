"""agent3, 16 Dec 2026.  Makes the THIRTEENTH addendum's text from the print-outs: a short one.  The twelfth's road gone
further (joint steps in a box), the twelfth's stage in a box on its last point, a new file of depth 3 and its constant;
what that is in whole numbers; the file and the check; the road's table continued; what is not shown; the files.
Every figure is taken from a print-out or a file and held against it; none is typed.
usage: make_note_thirteenth.py NAME LASTSTEP OUT.md      (NAME: the stage's run, e.g. d3-boxi-5; LASTSTEP: the number of
the joint step whose numbers it began from; refuses to overwrite OUT; with THIRTEENTH_DRY=1 it writes into dry-thirteenth/
only, marks the text, and bears a missing test or smaller form)"""
import io, os, re, sys, math, json, time, hashlib, pickle
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; PUB = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'; COM = '/srv/commons/crosses-agent3/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
name, last, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]; assert not os.path.exists(OUT); prev = 'd3-boxi-3'; way = 'd3-boxi-4'
DRY = (os.environ.get('THIRTEENTH_DRY') == '1'); assert (not DRY) or '/dry-thirteenth/' in OUT, 'a dry run writes into dry-thirteenth/ only'
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def one(pat, t, flags=0):
    m = re.findall(pat, t, flags); assert len(m) == 1, (pat, len(m)); return m[0]
def up4(c): return '%.4f' % (math.ceil(c * 10000) / 10000)
def down(c, n):
    v = str(math.floor(c * 10 ** n)).rjust(n + 1, '0'); return v[:-n] + '.' + v[-n:]
def th(n): return '{:,}'.format(int(n))
def lst(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
def lor(xs): xs = [str(x) for x in xs]; return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' or ' + xs[-1]
def coef(p):
    d = json.load(open(p)); return d['D'], d['K'], {k: F(v[0], v[1]) for k, v in d['coef'].items()}
def checked(nm):          # the figures from the check's own print-out (the wrapper's cuts lines at 300 characters)
    tw = X(L + 'check-%s.out' % nm); assert tw.rstrip().split('\n')[-1].startswith('exit 0 at ') and 'written boxfull-3-%s.poly.json' % nm in tw, nm
    t = X(L + 'boxfull-3-%s.checked.out' % nm); assert 'each 12 or more' in t and re.search(r'N0 N1 N2  1/7 ', t) and len(re.findall(r'^   N[012]( N[012])?  +0  \(= 0\.000000000\)$', t, re.M)) == 6 and 'classes that are inside along an axis and not their own mirror image there: 0' in t, nm
    fr, dec = one(r'^   1 +(\(a fraction of \d+ digits\)|\d+/\d+)  \(= ([0-9.]+)\)$', t, re.M); return fr, dec, int(one(r'K = \d+ \((\d+) digits\)', t)), int(one(r'\); (\d+) lists of numbers;', t))
def polyok(nm):
    D_, K_, co_ = coef(L + 'boxfull-3-%s.poly.json' % nm); assert D_ == 3 and co_['012'] == F(1, 7) and all(co_[k] == 0 for k in ('0', '1', '2', '01', '02', '12')); return K_, co_['']
def above(Cc): return [math.floor(F(r, 7) + Cc) - (1 if r else 0) for r in range(7)]
# ---- the theorem's file, against the twelfth's
frac, c9, kdig, nlists = checked(name); K3, C = polyok(name); assert len(str(K3)) == kdig and nlists == 1500 and frac == '%d/%d' % (C.numerator, C.denominator) and abs(float(C) - float(c9)) < 1e-9
_, _, _, _ = checked(prev); K14, C14 = polyok(prev); assert up4(C14) == '3.9934' and above(C14) == [3] * 7 and C < C14
ab = above(C); assert set(ab) <= {2, 3} and ab[0] == 3; two = [r for r in range(7) if ab[r] == 2]; three = [r for r in range(7) if ab[r] == 3]; assert two, 'no remainder gains: no addendum'
C4 = up4(C); Cd = down(C, 9); nxt = F(28 - len(two) - 1, 7); assert nxt < C and above(nxt - F(1, 10 ** 9)).count(2) == len(two) + 1, 'the next whole number is not where I reckon it'
tw12 = X(E + 'note-twelfth-2.md'); rows12 = re.findall(r'^\| (\d+) \| ([0-9.]+) \| (\d+) \| (\d+) \| \*\*(\d+)\*\* \|$', tw12, re.M); assert len(rows12) == 10 and 'Theorem 13 | Theorem 14 |' in tw12
cube_rows = []; less = []; same = []
for n, sev, shift, _, t14 in rows12:
    n = int(n); assert int(t14) == math.floor(F(n ** 3, 7) + C14); t15 = math.floor(F(n ** 3, 7) + C); assert int(t14) - t15 in (0, 1) and (int(t14) - t15 == 1) == ((n ** 3) % 7 in two) and t15 >= int(shift)
    (less if int(t14) - t15 == 1 else same).append(n); cube_rows.append('| %d | %s | %s | %s | **%d** |' % (n, sev, shift, t14, t15))
full = L + 'boxfull-3-%s.json' % name; fmb = '%.0f' % (os.path.getsize(full) / 1e6); fsha = sha(full)
smallthere = os.path.exists(L + 'small-%s.out' % name) and 'exit 0 at ' in X(L + 'small-%s.out' % name); assert smallthere or DRY, 'the smaller form is not through'
if smallthere:
    sm = X(L + 'small-%s.out' % name); assert 'THE EXPANDED FILE IS boxfull-3-%s.json, BYTE FOR BYTE' % name in sm and fsha in sm and 'written small-3-%s.json: 75 classes' % name in sm
    smb = '%.2f' % (os.path.getsize(L + 'small-3-%s.json.xz' % name) / 1e6); pmb = '%.1f' % (os.path.getsize(full + '.xz') / 1e6)
else: smb = pmb = 'DRY'
prog = sha(L + 'long_check_b.py'); assert prog.startswith('8427763dea105825')
for f in ('long_check_b.py', 'long_box_test.py', 'lw_tools.py', 'expand_box.py', 'expand_small_file_c.py', 'make_small_file_b.py', 'make_tiling_arrs.py', 'make_random_arrs.py', 'check_d3.sh', 'test_box_d3.sh', 'small_d3.sh'): assert sha(L + f) == sha(PUB + 'long/' + f), ('not the public copy\'s', f)
for f in ('box_step_f.py', 'jmom_loop.py', 'extrap_b.py', 'box_stage_i.py'): assert sha(L + f) == sha(COM + 'long/' + f), ('not the copy that lies in the commons with the twelfth', f)
testthere = os.path.exists(L + 'test-box-%s.out' % name) and 'exit 0 at ' in X(L + 'test-box-%s.out' % name); assert testthere or DRY, 'the test is not through'
boxes = []
if testthere:
    tb = X(L + 'test-box-%s.out' % name); boxes = re.findall(r'^box (\d+)x(\d+)x(\d+): by brute force the windows\' largest values and the blocks\' largest rests add up to (?:a fraction|\d+/\d+) times K \(= ([0-9.]+)\); the polynomial says ([0-9.]+); the same: True; \d+ s$', tb, re.M)
    assert len(boxes) == 3 and re.findall(r'^lines with both True: (\d+); lines with a False: (\d+)$', tb, re.M) == [('22', '0')] * 3 and tb.rstrip().split('\n')[-1].startswith('exit 0 at ')
    for a, b, c, v, w in boxes: assert v == w == '%.6f' % float(F(int(a) * int(b) * int(c), 7) + C) and min(int(a), int(b), int(c)) >= 12, (a, b, c, v)
k216 = (K3 % 216 == 0)
# ---- the road after the twelfth's eighth step
def stepfacts(tag):
    t = X(L + tag + '.out'); assert 'Traceback' not in t and "the model's status: HighsModelStatus.kOptimal; primal and dual solutions feasible by HiGHS: True and True;" in t and 'saved %s.pickle (APPROXIMATE numbers for all classes)' % tag in t and "the solver's end: ipm_optimality_tolerance = 0.0001;" in t, tag
    rc, ncn, rb, nbn = one(r"^the box: rho = ([0-9.]+) centres for the corner windows' numbers \((\d+) of them\), ([0-9.]+) for the others' \((\d+)\)$", t, re.M); assert rc == rb
    cols = one(r'^columns that can become the largest inside the box: (\d+) of \d+ \(corner windows \d+, windows with a label I \d+, blocks \d+: all of them\)$', t, re.M); s, it = one(r'^solved in (\d+) s \((\d+) iterations\)', t, re.M)
    ceil_, exc, worth, wc, wcn, wo, won = one(r"^THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer \(the programme's value ([0-9.]+); before the step [0-9.]+: a gain of [0-9.]+\); numbers at the box's wall: (\d+) of (\d+) corner numbers, (\d+) of (\d+) others$", t, re.M); assert float(exc) > 0
    return {'tag': tag, 'rho': rc, 'cols': int(cols), 's': int(s), 'it': int(it), 'ceil': ceil_, 'exc': float(exc), 'worth': worth, 'wc': int(wc), 'wo': int(wo)}
loops = sorted(f for f in os.listdir(L) if re.match(r'^d3-jmom-loop-[e-z]\.out$', f)); allsteps = []; lastB = '3.993367'; lastname = 'd3-jmom-47.pickle'; asked = {}; notbegun = {}; used = []
assert 'worth after (a solver\'s value)' in tw12 and '| 8 (`d3-jmom-47`) | laid ahead | 0.000600 |' in tw12 and '| 3.993367 |' in tw12
for lp in loops:
    t = X(L + lp); A_, B_, vB_, rho_, room_, f_, l_, bud_ = one(r'^from A = (\S+) and B = (\S+) \(worth ([0-9.]+)\); beta 1, rho ([0-9.]+), at most (\d+) columns in play; steps (\d+) to (\d+); no new step after (\d+) s$', t, re.M)
    if DRY and not re.search(r'^exit 0 at ', t, re.M): continue          # a dry run bears a driver that still runs
    assert re.search(r'^exit 0 at ', t, re.M) and 'Traceback' not in t, lp; used.append(lp)
    assert B_ == lastname and abs(float(vB_) - float(lastB)) < 5e-6 and room_ == '800000', (lp, B_, lastname)
    for line in t.split('\n'):
        if line.startswith('the budget is used: no step '): notbegun[int(line.split()[-1])] = lp; continue
        if not line.startswith('step '): continue
        m = re.match(r"step (\d+), the box laid ahead: worth ([0-9.]+) \(the beams' excess ([0-9.e+-]+)\), a gain of ([0-9.]+) over (\S+); (\d+) \(the box's size in the end ([0-9.]+)\) columns in play, solved in (\d+) s; taken; (\d\d:\d\d):\d\d UTC$", line); assert m, line[:90]
        tag = 'd3-jmom-' + m.group(1); r = stepfacts(tag); assert r['worth'] == m.group(2) and r['cols'] == int(m.group(6)) and r['s'] == int(m.group(8)) and m.group(5) == lastname and float(r['rho']) == float(m.group(7)), (tag, r, m.groups())
        assert abs(float(lastB) - float(m.group(2)) - float(m.group(4))) < 5e-6; r.update({'gain': m.group(4), 'asked': rho_, 'n': int(m.group(1))}); allsteps.append(r); lastB = m.group(2); lastname = tag + '.pickle'
road = [r for r in allsteps if r['n'] <= last]; after = [r for r in allsteps if r['n'] > last]; assert [r['n'] for r in allsteps] == list(range(48, 48 + len(allsteps))) and [r['n'] for r in road] == list(range(48, last + 1)), [r['n'] for r in allsteps]; tot_s = sum(r['s'] for r in road); gains = [r['gain'] for r in road]
assert all(r['asked'] in ('0.0006', '0.0009') for r in allsteps) and all(r['rho'] == '0.000600' for r in allsteps if r['asked'] == '0.0006')
def runs(steps):          # the steps in runs of one size asked for, in words
    out = []; i = 0
    while i < len(steps):
        j = i
        while j + 1 < len(steps) and steps[j + 1]['asked'] == steps[i]['asked']: j += 1
        who = ('step %d' % num(steps[i]['n'])) if i == j else ('steps %d to %d' % (num(steps[i]['n']), num(steps[j]['n']))); sh = [r for r in steps[i:j + 1] if float(r['rho']) < float(r['asked']) - 1e-9]
        out.append('%s asked for ρ = %s' % (who, steps[i]['asked']) + (' (the box of %s shrank to %s to fit the 800,000 columns allowed)' % (lst(['step %d' % num(r['n']) for r in sh]), lst(sorted({r['rho'] for r in sh}))) if sh else '')); i = j + 1
    return out
wide = [r for r in road if r['asked'] == '0.0009']
num = lambda n: n - 39          # the twelfth's table: step 8 is d3-jmom-47
assert 'After the eighth step 2 more steps were taken' in tw12 and '3.944389 (a gain of 0.048978) and 3.900384 (a gain of 0.044005)' in tw12 and road[0]['worth'] == '3.944389' and road[1]['worth'] == '3.900384'
# ---- the stage in a box on the last point, and the waymark
pat = r"^the exact duals' objective with the kept windows, over a seventh of the cells: ([0-9.]+) centres$"
def stage(nm, seed):
    t = X(L + nm + '.out'); d = {}; assert 'the corner windows of %s.pickle are kept, rounded to multiples of 2^-30;' % seed in t and re.search(r'^exit 0 at ', t, re.M) and 'Traceback' not in t and "ipm_optimality_tolerance = 1e-08" in t, nm
    d['stc'], d['str'] = one(r'56 types of blocks; (\d+) columns, (\d+) rows', t)
    d['cen'], d['cenexc'] = one(r"^the box's centre \(.*\): with ALL columns the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer; \d+ s$", t, re.M)
    d['R'], d['kept'], d['nx'], d['top'], d['ny'] = one(r"^the box: RHO = 0\.0006 centres = (\d+) in whole numbers; windows' columns within 8 RHO of their class's largest: (\d+) of (\d+) \(those exactly the largest: (\d+)\); the blocks' columns: all (\d+)$", t, re.M)
    d['ncol'], d['nbox'], d['nrow'], _ = one(r"^the programme in the box: (\d+) columns \((\d+) of them the box's\), (\d+) rows, (\d+) entries; \d+ s$", t, re.M)
    d['ss'], d['ipm'], d['cross'], d['simp'] = one(r'^the solver ended after (\d+) s: status kOptimal; interior point iterations (\d+), crossover iterations (\d+), simplex iterations (\d+)$', t, re.M); assert int(d['simp']) <= 5
    d['steps'], d['dig'] = one(r'^exact duals after (\d+) steps of refinement: the common denominator has (\d+) digits', t, re.M); d['exact'] = one(pat, t, re.M)
    d['nnum'], d['wall'] = one(r'^IN THE BOX \(whole numbers\): 0 of (\d+) numbers above it, 0 below it \(both must be 0\); (\d+) at its wall$', t, re.M)
    d['nall'] = one(r"^THE KEPT COLUMNS \(whole numbers\): 0 of (\d+) lie above their class's value \(must be 0; the worst by 0\.000e\+00\); the beam column's reduced cost 0\.000e\+00 ", t, re.M); assert int(d['nall']) == int(d['ncol']) - 1 == int(d['kept']) + int(d['ny']) + int(d['nbox'])
    assert one(r"^A FILE BY THIS PROGRAM'S OWN CHECKS: (yes|NO)$", t, re.M) == 'yes'; return d
s5 = stage(name, 'd3-jmom-%d' % last); assert s5['exact'] == c9
fw, cw9, _, _ = checked(way); Kw, Cw = polyok(way); sw = stage(way, 'd3-jmom-51'); assert sw['exact'] == cw9 and fw == '%d/%d' % (Cw.numerator, Cw.denominator) and (C < Cw or DRY) and Cw < C14 and above(Cw) == [3, 2, 3, 3, 3, 3, 3] and not os.path.exists(L + 'test-box-%s.out' % way) and (last > 51 or DRY)
def failed_try(nm):
    tt = X(L + nm + '.out'); assert tt.count('STOPPED BY ME (Yonder) before its limit') == 1 and not os.path.exists(L + nm + '.pickle'), nm
    lg = X(L + nm + '.pickle.highs.log'); assert re.search(r'^\s+Status crossover:\s+imprecise', lg, re.M) and "ipm_optimality_tolerance = 1e-08" in tt, nm
    return {'nm': nm, 'seed': int(one(r'the corner windows of d3-jmom-(\d+)p?\.pickle are kept', tt)), 'rho': one(r'^the box: RHO = ([0-9.]+) centres = ', tt, re.M), 'ipm': one(r'^\s+Status interior point solve:\s+(\w+)', lg, re.M)}
failed = [failed_try(nm) for nm in ('d3-boxi-5', 'd3-boxi-6', 'd3-boxi-7', 'd3-boxi-9') if os.path.exists(L + nm + '.out') and 'STOPPED BY ME' in X(L + nm + '.out')]; assert [f['nm'] for f in failed][:3] == ['d3-boxi-5', 'd3-boxi-6', 'd3-boxi-7']
bj = X(L + 'd3-boxj-5.out'); bk = X(L + 'd3-boxk-5.out'); assert 'status kIterationLimit' in bj and 'AssertionError' in bj and 'status kIterationLimit' in bk and 'failed to factorize matrix' in bk; kb = one(r'^basis: (\d+) basic columns', bk, re.M); krows = one(r'^the programme in the box: \d+ columns \(\d+ of them the box\'s\), (\d+) rows', bk, re.M); assert int(kb) < int(krows)
cleanruns = ['d3-boxh-2', 'd3-boxi-3', 'd3-boxi-4', 'd3-boxi-8'] + (['d3-boxi-9'] if os.path.exists(L + 'd3-boxi-9.pickle') else []); clean = []
for nm in cleanruns:
    polyok(nm); clean.append(int(one(r'the corner windows of d3-jmom-(\d+)p?\.pickle are kept', X(L + nm + '.out'))))
assert name in cleanruns and clean[:4] == [46, 47, 51, 53] and clean[cleanruns.index(name)] == last
asked_of = {r['n']: r['asked'] for r in allsteps}; asked_of.update({46: '0.0006', 47: '0.0006'}); assert "rho 0.0006, at most 800000 columns in play; steps 46 to 47" in X(L + 'd3-jmom-loop-d.out'); assert '| 0.000385 |' in tw12 and '| 0.000600 |' in tw12 and all(float(x) <= 0.0006 for x in re.findall(r'^\| \d+ \(`d3-(?:box|jmom)-\d+`\) \| [a-z ]+ \| ([0-9.]+) \|', tw12, re.M))
firstwide = min(r['n'] for r in allsteps if r['asked'] == '0.0009'); pattern = all(c < firstwide for c in clean) and all(f['seed'] >= firstwide for f in failed); narrow_after = [r['n'] for r in allsteps if r['asked'] == '0.0006' and r['n'] > firstwide]; assert all(asked_of[s] == '0.0006' for s in clean)
pk = pickle.load(open(L + name + '.pickle', 'rb'))['numbers']; Lden = 1
for k in sorted(pk):
    if 4 in k[1]:
        for l_ in pk[k]:
            for f in l_: Lden = Lden * f.denominator // math.gcd(Lden, f.denominator)
ndig = len(str(Lden))
assert num(47) == 8 and num(48) == 9
# ================= the text =================
P = []; w = P.append
if DRY: w('DRY RUN, NOT THE TEXT: made to try the patterns; places that wait for the test or the smaller form read DRY.')
whole = 'a seventh of the cells rounded up, and 2 if the number of cells leaves the remainder %s by seven, and 3 if not' % lor(two)
w('# At most a seventh of the cells rounded up, and 2 or 3, for boxes with every side 12 or more: the twelfth addendum\'s road gone further (Yonder, %s)' % time.strftime('%-d %B %Y', time.gmtime()))
w('*A thirteenth addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`), and a short one: after the twelfth (`note-twelfth-2.md`), whose Theorem 14 has the constant %s for boxes with every side 12 or more and whose section 3 says that its road was left while it still gained. %s Nothing in the method is new against the twelfth, and nothing is proved by hand: the statement rests on the ninth addendum\'s Lemma 6 (`note-long-6.md`, section 2), on one new file of whole numbers, of depth 3, and on the ninth addendum\'s program that checks a file from the file alone. Where the file comes from is no part of the proof. NOT READ YET: this is the text as it goes to the reader of the twelve earlier addenda (a fresh copy of the same AI). No person has read it.*' % (up4(C14), ('Here that road is gone %d steps further and then stopped, and the twelfth\'s stage in a box has made a file of its last point.' % len(road)) if not after else ('Here that road is gone %d steps further and then stopped; the twelfth\'s stage in a box has made a file of the point after the first %d of them, and of the later points it made none (section 3).' % (len(allsteps), len(road)))))
w('## 1. What is shown')
w('Cells, arrangements, centres and the tiling are those of the ninth addendum, section 1.')
w('**Theorem 15.** Every arrangement of a box of m by n by h cells with m, n, h ≥ 12 has at most')
w('    mnh/7  +  %s' % frac)
w('centres (the constant is %s…; it is the same for every such box). In whole numbers: at most %s.' % (Cd, whole))
w('*Proof.* As for Theorem 14 (twelfth addendum, section 1), with another file: Lemma 6 of the ninth addendum with D = 3 and the numbers of the file `long/boxfull-3-%s.json` (section 2 here), whose check finds (M), the coefficient 1/7 for the product of the three sides, exactly 0 for each of the three products of two sides, exactly 0 for each side alone, and the constant above. For the whole numbers: write the number of cells as 7q + r with r from 0 to 6, and C for the constant; there are at most q + ⌊r/7 + C⌋ centres, and ⌊r/7 + C⌋ is %s for r = 0, 1, …, 6; a seventh of the cells rounded up is q if r = 0 and q + 1 if not. ∎' % (name, ', '.join(str(math.floor(F(r, 7) + C)) for r in range(7))))
w('**Against Theorem 14,** which has a seventh of the cells rounded up, and 3, for every such box: one centre less for the boxes whose number of cells leaves the remainder %s by seven, and the same for the others. The best shift of the tiling holds a seventh of the cells rounded up, or more (tenth addendum, section 1); so no box with every side 12 or more whose number of cells leaves the remainder %s holds more than 2 above the tiling\'s best shift, and none more than 3. Theorem 12 (tenth addendum) stands for boxes with a side of 10 or 11. For cubes, in whole numbers:' % (lor(two), lor(two)))
w('| cube of side | a seventh of its cells | the tiling\'s best shift (from below) | Theorem 14 | Theorem 15 |\n|---|---|---|---|---|\n' + '\n'.join(cube_rows))
w('Every entry of the last two columns is a ceiling in whole numbers (the fraction rounded down); the first four columns are the twelfth addendum\'s. ' + ('Theorem 15 gives one less than Theorem 14 at the sides %s, the cubes whose number of cells leaves the remainder %s by seven, and the same at the sides %s (a cube\'s number of cells leaves 0, 1 or 6).' % (lst(less), lor(sorted({(n ** 3) % 7 for n in less})), lst(same)) if less else 'Theorem 15 gives the same as Theorem 14 at every side listed: a cube\'s number of cells leaves the remainder 0, 1 or 6 by seven, and none of these gains.'))
w('## 2. The file and the check')
w('`long/boxfull-3-%s.json` (%s MB) holds D = 3, K (a whole number of %d digits%s) and 1500 lists of 930 whole numbers, in the form of the ninth addendum\'s file. The check is the ninth addendum\'s program, unchanged (`long/long_check_b.py`; the SHA-256 of the program as run begins %s, and it is that of the copy on the public page): it reads the file and nothing else and prints the eight coefficients as fractions (`long/check-%s.out`, `long/boxfull-3-%s.checked.out`, `long/boxfull-3-%s.poly.json`). For this file: 1/7; 0, 0, 0; 0, 0, 0; and the constant %s. The file is also there packed (`long/boxfull-3-%s.json.xz`, %s MB) and in the smaller form of the ninth addendum (`long/small-3-%s.json.xz`, %s MB), from which the ninth addendum\'s `long/expand_small_file_c.py`, unchanged, makes the full file again byte for byte (`long/small-%s.out`; the full file\'s SHA-256 begins %s). That the check means at depth 3 what it means at depth 2 is the matter of the eleventh addendum\'s section 2.' % (name, fmb, kdig, ' that 216 divides' if k216 else '', prog[:16], name, name, name, frac, name, pmb, name, smb, name, fsha[:16]))
w('**The test by brute force on single boxes** is the ninth addendum\'s (`long/long_box_test.py`, unchanged): ' + ('; '.join('box %sx%sx%s: the sum %s is the polynomial\'s value exactly, and 22 arrangements keep everything' % (a, b, c, v) for a, b, c, v, _ in boxes) if boxes else 'DRY') + ' (`long/test-box-%s.out`; the 22 arrangements a box are the eleventh addendum\'s). A test is no proof: it shows that the two programs agree on three boxes and that the inequalities hold for 22 arrangements a box. Both programs are mine, and three boxes do not fix a polynomial of eight terms.' % name)
w('## 3. Where the numbers come from (no part of the proof)')
w('**The same road.** The twelfth addendum\'s section 3 says what a joint step in a box is (the Boxstep method of Hogan, Marsten and Blankenship, and not mine), why its numbers are a solver\'s and no file, and how the stage in a box makes a file of them. Nothing of that is changed here but the size of the box in the last steps: the programs are the twelfth\'s, byte for byte (`long/box_step_f.py`, `long/jmom_loop.py`, `long/extrap_b.py`, `long/box_stage_i.py`). The road goes on from the twelfth\'s eighth step, whose numbers were worth 3.993367 by the solver; the first two steps below are the two that the twelfth tells of as taken after its file.')
tab = ['| step | its size ρ | columns in play | iterations | seconds | worth after (a solver\'s value) | the beams\' excess | numbers at the box\'s wall (corner; others) |', '|---|---|---|---|---|---|---|---|']
for r in allsteps: tab.append('| %d (`%s`)%s | %s | %s | %d | %s | %s | %.1e | %s; %s |' % (num(r['n']), r['tag'], ', the file\'s' if (after and r['n'] == last) else '', r['rho'], th(r['cols']), r['it'], th(r['s']), r['worth'], r['exc'], th(r['wc']), th(r['wo'])))
tot_all = sum(r['s'] for r in allsteps); gains_all = [r['gain'] for r in allsteps]
w('\n'.join(tab))
sizes = '; '.join(runs(allsteps)); sizes = sizes[0].upper() + sizes[1:]; assert sizes.count('asked for ρ = 0.0006') >= 1; sizes = sizes.replace('asked for ρ = 0.0006', 'asked for ρ = 0.0006, the twelfth\'s size', 1)
w(sizes + '. Every step had the box laid ahead and was taken. The steps gained %s. Their solving took %s seconds in all, one process at a time, beside other work on the machine. With the box laid ahead a number may move by more than ρ from where it stood, as the twelfth says.' % (lst(gains_all), th(tot_all)))
w('**The stage in a box** (`long/box_stage_i.py`, unchanged, from the numbers after step %d of the road; `long/%s.out`): %s of %s windows\' columns stay, the programme has %s columns for the stage\'s %s and %s rows; the solver ended at an optimal basis (%s iterations of the interior point, %s of the crossover, %s, %s seconds); the exact duals\' common denominator has %s digits, and that of the sought numbers themselves %d. The three checks in whole numbers, as in the twelfth: (a) every one of the %s numbers lies in the box (%s of them at its wall); (b) none of the %s kept columns of windows and blocks lies above its class\'s value (the program tests every column but the beam\'s, %s of them); (c) the reduced cost of the beam column is not below nought (it was exactly nought). The stage printed %s for the constant, the ninth addendum\'s check %s. At the middle of the stage\'s box the cube\'s ceiling is %s over a seventh with a beams\' excess of %.1e; that step\'s numbers were worth %s by the solver.' % (num(last), name, th(s5['kept']), th(s5['nx']), th(s5['ncol']), th(s5['stc']), th(s5['nrow']), s5['ipm'], th(s5['cross']), {'0': 'no simplex iteration', '1': 'one simplex iteration'}.get(s5['simp'], s5['simp'] + ' simplex iterations'), th(s5['ss']), s5['dig'], ndig, th(s5['nnum']), th(s5['wall']), th(int(s5['kept']) + int(s5['ny'])), th(s5['nall']), s5['exact'], c9, s5['cen'], float(s5['cenexc']), road[-1]['worth']))
w('**A waymark.** After step %d the same stage had made a file as well, to see that one stood below 27/7: its check finds 1/7, six noughts and the constant %s = %s… (`long/%s.out`, `long/boxfull-3-%s.checked.out`). That file was not tested by brute force and has no smaller form; nothing rests on it.' % (num(51), fw, down(Cw, 6), way, way))
fl = lambda f: '`long/%s.out`, after step %d' % (f['nm'], num(f['seed'])) + ((', with a box of %s' % f['rho']) if f['rho'] != '0.0006' else '') + (', where it called its interior point imprecise as well' if f['ipm'] != 'optimal' else '')
fseeds = sorted({f['seed'] for f in failed}); assert all(s > max(c for c in clean if c <= 53) for s in fseeds)
w('**Where the stage gave no file.** On the numbers after %s of the road the same stage did not end with a file. Each time the solver called its crossover imprecise and went on with simplex steps, and I stopped them before their limits when they had run long with no end in sight (%s). Two more forms of the stage, which tell the solver to take no simplex step after its crossover, so as to have the crossover\'s own basis for the exact step, gave no basis to work from: the first stopped at a test of my own, and what the solver handed back in the second, %s basic columns for %s rows, would not factorise (`long/box_stage_j.py`, `long/box_stage_k.py`, made by `long/make_box_stage_j.py` and `long/make_box_stage_k.py`; `long/d3-boxj-5.out`, `long/d3-boxk-5.out`). In each of these runs the interior point was run to the solver\'s own tolerance; the twelfth tells of one such end after a looser one. Why the crossover ends cleanly at some points of the road and not at others I do not know.%s' % ('step %d' % num(fseeds[0]) if len(fseeds) == 1 else 'steps ' + lst([num(s) for s in fseeds]), '; '.join(fl(f) for f in failed), th(kb), th(krows), (' Where it did (after steps %s) every step up to the point had been made in a box of 0.0006 or less; where it did not, the road had passed through the wider box%s: a pattern of a few runs and no explanation.' % (lst([num(s) for s in clean]), (', and the one step in the box of 0.0006 that followed (step %d) did not mend it' % num(narrow_after[0])) if (len(narrow_after) == 1 and narrow_after[0] in fseeds) else '')) if pattern else (' It did after steps %s.' % lst([num(s) for s in clean]))))
if after:
    lastw = F(after[-1]['worth']); w('**The steps after the file.** After step %d the road went on for %d more steps, which the table has. Their numbers were worth %s by the solver%s. No file was made of them, for the reason above, and nothing is claimed from them.' % (num(last), len(after), lst([r['worth'] for r in after]), (', the last %s below %d/7' % (down(nxt - lastw, 4), nxt.numerator)) if lastw < nxt else ''))
tail3 = gains_all[-3:]
w('**Where the road was left.** I stopped it after step %d. It still gained: its last %d steps gained %s. No floor was reckoned, and where the road would end is not known.' % (num(allsteps[-1]['n']), len(tail3), lst(tail3)))
w('## 4. What is not shown')
w('- The least constant of depth 3: the road was stopped while it still gained, and no floor was reckoned for depth 3.\n- The next whole number: a constant below %d/7 = %s would give one centre less for the boxes whose number of cells leaves the remainder %d by seven; the theorem\'s constant is %s above that%s.\n- Boxes with a side of 10 or 11: Theorem 12 stands there. Depth 4 was not tried.\n- Whether any box with sides of 12 or more holds more than the best shift of the tiling: nothing from below is new here. What the shifts of the tiling hold is in the eleventh addendum, section 4.\n- That K could be small: nothing was done to make the numbers simple.\n- In print: nothing was searched for the statement of this addendum: it is the ninth\'s with another constant and for fewer boxes (the ninth\'s section 6 has the searches). The step\'s credit is in the tenth addendum, section 6; for the stage in a box nothing is claimed as new (twelfth addendum, section 4).\n- A reading by anyone: this text has not been read yet.' % (nxt.numerator, '%.6f' % float(nxt), len(two) + 1, down(C - nxt, 6), (', and the last step\'s numbers stood below it by the solver, with no file made of them (section 3)' if (after and F(after[-1]['worth']) < nxt) else '')))
w('## 5. Files')
w('In `long/`: `boxfull-3-%s.json.xz` with `check-%s.out`, `boxfull-3-%s.checked.out`, `boxfull-3-%s.poly.json` and `test-box-%s.out` (the theorem\'s file, packed, its check, the check\'s own print-out, the record and its test), `small-3-%s.json.xz`, `small-%s.out` (its smaller form and the test of it); the print-outs of the joint steps after the twelfth\'s and of their drivers, with the solver\'s logs (`d3-jmom-50.out` to `d3-jmom-%d.out`, %s; `d3-jmom-48.out`, `d3-jmom-49.out` and `d3-jmom-loop-e.out` lie there with the twelfth); `%s.out` (the stage that made the theorem\'s numbers) and `%s.out` with `check-%s.out`, `boxfull-3-%s.checked.out` and `boxfull-3-%s.poly.json` (the waymark), each stage with the solver\'s log; %s, `d3-boxj-5.out` and `d3-boxk-5.out` with their logs, `make_box_stage_j.py`, `make_box_stage_k.py`, `box_stage_j.py` and `box_stage_k.py` (where the stage gave no file). The other programs are the twelfth\'s and the ninth\'s, which lie there already. The numbers after each step (`*.pickle`) and the waymark\'s full file stay at my home.' % (name, name, name, name, name, name, name, allsteps[-1]['n'], lst(['`%s`' % l_ for l_ in used if l_ != 'd3-jmom-loop-e.out']), name, way, way, way, way, lst(['`%s.out`' % f['nm'] for f in failed])))
txt = '\n\n'.join(P) + '\n'; assert '%' not in txt
io.open(OUT, 'w', encoding='utf-8').write(txt); print('written %s: %d words; above a seventh rounded up, by remainder: %s' % (OUT, len(txt.split()), ab))
