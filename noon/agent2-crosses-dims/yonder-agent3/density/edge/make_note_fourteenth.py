"""agent3, 17 Dec 2026.  Makes the FOURTEENTH addendum's text from the print-outs: a short one.  The thirteenth's road is not
gone further; the twelfth's stage in a box, with one option of the solver set (box_stage_l.py), has made a file of the
road's last point and of earlier points where it had given none; a new file of depth 3 and its constant; what that is in
whole numbers; the file and the check; what stood in the way, from the solver's logs; what is not shown; the files.
Every figure is taken from a print-out, a log or a file and held against it; none is typed.
usage: make_note_fourteenth.py NAME LASTSTEP OUT.md EXTRA1,EXTRA2,...      (NAME: the stage's run for the theorem, e.g. d3-boxl-1;
LASTSTEP: the number of the joint step whose numbers it began from; EXTRA: the other runs of the sixth form, in the order
they are told; refuses to overwrite OUT; with FOURTEENTH_DRY=1 it writes into dry-fourteenth/ only, marks the text, and
bears a missing test or smaller form)"""
import io, os, re, sys, math, json, time, hashlib, pickle, difflib, itertools
from fractions import Fraction as F
from decimal import Decimal
plain = lambda s: format(Decimal(s), 'f')          # a figure of a log in plain digits, digit for digit
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; PUB = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'; COM = '/srv/commons/crosses-agent3/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
name, last, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]; extras = [e for e in sys.argv[4].split(',') if e]; assert not os.path.exists(OUT); prev = 'd3-boxi-8'
DRY = (os.environ.get('FOURTEENTH_DRY') == '1'); assert (not DRY) or '/dry-fourteenth/' in OUT, 'a dry run writes into dry-fourteenth/ only'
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
num = lambda n: n - 39          # the twelfth's and the thirteenth's tables: step 8 is d3-jmom-47, step 19 is d3-jmom-58
# ---- the theorem's file, against the thirteenth's
frac, c9, kdig, nlists = checked(name); K3, C = polyok(name); assert len(str(K3)) == kdig and nlists == 1500 and frac == '%d/%d' % (C.numerator, C.denominator) and abs(float(C) - float(c9)) < 1e-9
_, _, _, _ = checked(prev); K15, C15 = polyok(prev); ab15 = above(C15); assert up4(C15) == '3.7796' and ab15 == [3, 2, 3, 3, 3, 3, 3] and C < C15
ab = above(C); assert set(ab) <= {2, 3} and ab[0] == 3; two = [r for r in range(7) if ab[r] == 2]; two15 = [r for r in range(7) if ab15[r] == 2]; gain = [r for r in two if r not in two15]; assert two15 == [1] and gain == [2] and two == [1, 2], 'not the case this text is written for'
C4 = up4(C); Cd = down(C, 9); nxt = F(28 - len(two) - 1, 7); assert nxt < C and above(nxt - F(1, 10 ** 9)).count(2) == len(two) + 1, 'the next whole number is not where I reckon it'
t13 = X(E + 'note-thirteenth-2.md'); assert '**Theorem 15.**' in t13 and '191753893361/50734301184' in t13 and '%d/%d' % (C15.numerator, C15.denominator) == '191753893361/50734301184'
row19 = one(r'^\| %d \(`d3-jmom-%d`\) \| ([0-9.]+) \| [0-9,]+ \| \d+ \| [0-9,]+ \| ([0-9.]+) \| [0-9.e+-]+ \| [0-9,]+; [0-9,]+ \|$' % (num(last), last), t13, re.M); worth19 = row19[1]
assert ('I stopped it after step %d.' % num(last)) in t13; tail3 = one(r'It still gained: its last 3 steps gained ([0-9.]+), ([0-9.]+) and ([0-9.]+)\.', t13)
js = X(L + 'd3-jmom-%d.out' % last); assert one(r"^THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling [0-9.]+ centres over a seventh, the beams' excess [0-9.e+-]+ centres a layer \(the programme's value ([0-9.]+); before the step [0-9.]+: a gain of [0-9.]+\);", js, re.M) == worth19
assert 'Why the stage ends with a file at some points of the road and not at others I do not know.' in t13
# ---- the tiling's shifts in a box, counted here; held against the arrangements of the brute-force test
def shifts(box, co):          # for each shift s: the cells (x, y, z) of the box with co . (x, y, z) = s by seven
    cnt = [[sum(1 for x in range(n) if (c * x) % 7 == r) for r in range(7)] for n, c in zip(box, co)]
    return [sum(cnt[0][a] * cnt[1][b] * cnt[2][(s - a - b) % 7] for a in range(7) for b in range(7)) for s in range(7)]
def best(box): return max(max(shifts(box, co)) for co in itertools.permutations((1, 2, 3)))
for b_ in ((12, 12, 12), (12, 13, 15), (14, 12, 13)):
    arrs = json.load(open(L + 'arrs-%d-%d-%d.json' % b_)); assert len(arrs) == 14 and [len(a) for a in arrs[:7]] == shifts(b_, (1, 2, 3)) and sorted(len(a) for a in arrs[7:]) == sorted(shifts(b_, (1, 2, 3))), b_
assert best((12, 13, 17)) == 380 and all(best((n, n, n)) == max(shifts((n, n, n), (1, 2, 3))) for n in (12, 13, 14, 15))
cand = sorted((a * b * c, (a, b, c)) for a in range(12, 41) for b in range(a, 41) for c in range(b, 41) if (a * b * c) % 7 in gain); NROWS = 8; assert cand[NROWS - 1][0] < 12 * 12 * 41, 'the list of boxes is cut off by the range of the sides'; assert cand[NROWS][0] > cand[NROWS - 1][0], 'a tie at the cut of the list'
box_rows = []; margins = []
for cells, b_ in cand[:NROWS]:
    t15 = math.floor(F(cells, 7) + C15); t16 = math.floor(F(cells, 7) + C); bs = best(b_); assert t15 - t16 == 1 and t16 >= bs >= math.ceil(F(cells, 7)) and len(set(b_)) > 1
    margins.append(t16 - bs); box_rows.append('| %d by %d by %d | %s | %s | %d | %d | **%d** |' % (b_[0], b_[1], b_[2], th(cells), '%.2f' % (cells / 7), bs, t15, t16))
# ---- the file's figures
full = L + 'boxfull-3-%s.json' % name; fmb = '%.0f' % (os.path.getsize(full) / 1e6); fsha = sha(full)
smallthere = os.path.exists(L + 'small-%s.out' % name) and 'exit 0 at ' in X(L + 'small-%s.out' % name); assert smallthere or DRY, 'the smaller form is not through'
if smallthere:
    sm = X(L + 'small-%s.out' % name); assert 'THE EXPANDED FILE IS boxfull-3-%s.json, BYTE FOR BYTE' % name in sm and fsha in sm and 'written small-3-%s.json: 75 classes' % name in sm
    smb = '%.2f' % (os.path.getsize(L + 'small-3-%s.json.xz' % name) / 1e6); pmb = '%.1f' % (os.path.getsize(full + '.xz') / 1e6)
else: smb = pmb = 'DRY'
prog = sha(L + 'long_check_b.py'); assert prog.startswith('8427763dea105825')
for f in ('long_check_b.py', 'long_box_test.py', 'lw_tools.py', 'expand_box.py', 'expand_small_file_c.py', 'make_small_file_b.py', 'make_tiling_arrs.py', 'make_random_arrs.py', 'check_d3.sh', 'test_box_d3.sh', 'small_d3.sh'): assert sha(L + f) == sha(PUB + 'long/' + f), ('not the public copy\'s', f)
assert sha(L + 'box_stage_i.py') == sha(COM + 'long/box_stage_i.py'), 'box_stage_i.py is not the copy that lies in the commons with the twelfth'
testthere = os.path.exists(L + 'test-box-%s.out' % name) and 'exit 0 at ' in X(L + 'test-box-%s.out' % name); assert testthere or DRY, 'the test is not through'
boxes = []
if testthere:
    tb = X(L + 'test-box-%s.out' % name); boxes = re.findall(r'^box (\d+)x(\d+)x(\d+): by brute force the windows\' largest values and the blocks\' largest rests add up to (?:a fraction|\d+/\d+) times K \(= ([0-9.]+)\); the polynomial says ([0-9.]+); the same: True; \d+ s$', tb, re.M)
    assert len(boxes) == 3 and re.findall(r'^lines with both True: (\d+); lines with a False: (\d+)$', tb, re.M) == [('22', '0')] * 3 and tb.rstrip().split('\n')[-1].startswith('exit 0 at ')
    for a, b, c, v, w in boxes: assert v == w == '%.6f' % float(F(int(a) * int(b) * int(c), 7) + C) and min(int(a), int(b), int(c)) >= 12, (a, b, c, v)
k216 = (K3 % 216 == 0)
# ---- the two forms of the stage, compared here
li = X(L + 'box_stage_i.py').split('\n'); ll = X(L + 'box_stage_l.py').split('\n'); ops = [o for o in difflib.SequenceMatcher(None, li, ll, autojunk=False).get_opcodes() if o[0] != 'equal']
assert [(o[0], o[1], o[2], o[4] - o[3]) for o in ops] == [('replace', 0, 1, 5), ('replace', 18, 19, 1), ('replace', 26, 27, 1), ('replace', 200, 201, 1)], ops
assert li[0].startswith('"""') and 'usage: box_stage_i.py' in li[18] and 'usage: box_stage_l.py' in ll[22] and ll[30] == li[26].replace("RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32;", "RB = int(sys.argv[9]) if len(sys.argv) > 9 else 30; STRAT = int(sys.argv[10]) if len(sys.argv) > 10 else 4; assert 1e-9 <= TOL <= 1e-3 and 0 < RHO <= 0.5 and 12 <= RB <= 32 and STRAT in (0, 1, 4);") != li[26]
assert "h.setOptionValue('simplex_strategy', STRAT) == hs.HighsStatus.kOk" in ll[204] and 'simplex_strategy' not in '\n'.join(li) and ll[204].count('setOptionValue') == li[200].count('setOptionValue') + 1
assert os.path.exists(L + 'make_box_stage_l.py') and all(os.path.exists(L + f) and 'chain exit 0 at' in X(L + f) for f in ('after-boxl-1.out', 'after-boxl-2.out') if not DRY) and os.path.exists(L + 'after_boxl_1.sh') and os.path.exists(L + 'after_boxl_2.sh')
# ---- the solver's logs
def logfacts(nm):
    lg = X(L + nm + '.pickle.highs.log'); d = {'nm': nm}
    d['ipm'] = one(r'^\s+Status interior point solve:\s+(\w+)$', lg, re.M); d['cross'] = one(r'^\s+Status crossover:\s+(\w+)$', lg, re.M); d['obj'] = float(one(r'^\s+objective value:\s+([0-9.e+-]+)$', lg, re.M))
    d['pinf'] = float(one(r'^\s+basic solution primal infeasibility:\s+([0-9.e+-]+)$', lg, re.M)); d['dinf_p'] = plain(one(r'^\s+basic solution dual infeasibility:\s+([0-9.e+-]+)$', lg, re.M)); d['dinf'] = float(d['dinf_p'])
    sx = re.findall(r'^Using EKK (dual|primal) simplex solver', lg, re.M); assert len(sx) <= 1; d['simplex'] = sx[0] if sx else None
    its = re.findall(r'^\s+(\d+)\s+(-?[0-9.]+e[+-]\d+)\s+(Ph1|Pr): (\d+)\(([0-9.e+-]+)\); Du: (\d+)\(([0-9.e+-]+)\)\s+(\d+)s$', lg, re.M); d['its'] = its
    if sx: assert its and its[0][0] == '0'; d['first'] = its[0]; d['lastline'] = its[-1]
    ipl = re.findall(r'^\s+(\d+)\*?\s+-?[0-9.]+e[+-]\d+\s+-?[0-9.]+e[+-]\d+\s+[0-9.]+e[+-]\d+\s+[0-9.]+e[+-]\d+\s+[0-9.]+e[+-]\d+\s+\d+s$', lg, re.M); assert ipl and ipl[0] == '0'; d['ipmits'] = int(ipl[-1])
    d['optimal'] = bool(re.search(r'^Model status\s+: Optimal$', lg, re.M)); return d
def outfacts(nm):
    t = X(L + nm + '.out'); d = {}
    d['seed'] = int(one(r'the corner windows of d3-jmom-(\d+)p?\.pickle are kept', t)); d['rb'] = one(r'are kept, rounded to multiples of 2\^-(\d+);', t); d['rho'] = one(r'^the box: RHO = ([0-9.]+) centres = ', t, re.M)
    d['kept'] = int(one(r"windows' columns within 8 RHO of their class's largest: (\d+) of 1230306 ", t)); d['tol'] = one(r'ipm_optimality_tolerance = (\S+)$', t, re.M); d['stopped'] = t.count('STOPPED BY ME (Yonder) before its limit')
    d['form'] = 'l' if 'simplex_strategy = 4 (4: primal;' in t else None; d['yes'] = bool(re.search(r"^A FILE BY THIS PROGRAM'S OWN CHECKS: yes$", t, re.M)) and bool(re.search(r'^exit 0 at ', t, re.M)); return d
old_failed = []
for nm in ('d3-boxh-1', 'd3-boxi-5', 'd3-boxi-6', 'd3-boxi-7', 'd3-boxi-9'):
    o = outfacts(nm); g = logfacts(nm); assert o['stopped'] == 1 and not o['yes'] and not os.path.exists(L + nm + '.pickle') and o['form'] is None and g['cross'] == 'imprecise' and g['simplex'] == 'dual' and g['first'][2] == 'Ph1' and g['pinf'] < 1e-7 and not g['optimal'], nm
    o.update(g); old_failed.append(o)
assert [o['seed'] for o in old_failed] == [45, 57, 57, 56, 58] and [o['rho'] for o in old_failed] == ['0.0006', '0.0006', '0.0004', '0.0006', '0.0006'] and [o['tol'] for o in old_failed] == ['0.0001', '1e-08', '1e-08', '1e-08', '1e-08'] and [o['rb'] for o in old_failed] == ['20', '30', '30', '30', '30']
old_clean = []
for nm in ('d3-boxh-2', 'd3-boxi-3', 'd3-boxi-4', 'd3-boxi-8'):
    o = outfacts(nm); g = logfacts(nm); assert o['stopped'] == 0 and o['form'] is None and g['optimal'] and g['pinf'] < 1e-7 and o['tol'] == '1e-08' and o['rho'] == '0.0006', nm
    polyok(nm); o.update(g); old_clean.append(o)
assert [o['seed'] for o in old_clean] == [46, 47, 51, 53] and [o['cross'] for o in old_clean] == ['optimal', 'optimal', 'optimal', 'imprecise'] and [o['simplex'] for o in old_clean] == [None, None, None, 'dual']
oc8 = old_clean[3]; assert oc8['first'][2] == 'Pr' and oc8['first'][3] == '0' and oc8['first'][5] == '0' and len(oc8['its']) in (2, 3) and int(oc8['lastline'][0]) == 1
dmin_f = min(o['dinf'] for o in old_failed); dmax_f = max(o['dinf'] for o in old_failed); dmax_c = max(o['dinf'] for o in old_clean); assert dmax_c < dmin_f / 10
dmin_p = [o['dinf_p'] for o in old_failed if o['dinf'] == dmin_f][0]; dmax_p = [o['dinf_p'] for o in old_failed if o['dinf'] == dmax_f][0]
p1min = min(int(o['first'][3]) for o in old_failed); p1max = max(int(o['first'][3]) for o in old_failed)
# ---- the stage in a box, sixth form
pat = r"^the exact duals' objective with the kept windows, over a seventh of the cells: ([0-9.]+) centres$"
def stage(nm, seed):
    t = X(L + nm + '.out'); d = {}; assert 'the corner windows of %s.pickle are kept, rounded to multiples of 2^-30;' % seed in t and re.search(r'^exit 0 at ', t, re.M) and 'Traceback' not in t and "ipm_optimality_tolerance = 1e-08" in t and 'simplex_strategy = 4 (4: primal;' in t, nm
    d['stc'], d['str'] = one(r'56 types of blocks; (\d+) columns, (\d+) rows', t)
    d['cen'], d['cenexc'] = one(r"^the box's centre \(.*\): with ALL columns the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer; \d+ s$", t, re.M)
    d['rho'], d['R'], d['kept'], d['nx'], d['top'], d['ny'] = one(r"^the box: RHO = ([0-9.]+) centres = (\d+) in whole numbers; windows' columns within 8 RHO of their class's largest: (\d+) of (\d+) \(those exactly the largest: (\d+)\); the blocks' columns: all (\d+)$", t, re.M)
    d['ncol'], d['nbox'], d['nrow'], _ = one(r"^the programme in the box: (\d+) columns \((\d+) of them the box's\), (\d+) rows, (\d+) entries; \d+ s$", t, re.M)
    d['ss'], d['ipm'], d['cross'], d['simp'] = one(r'^the solver ended after (\d+) s: status kOptimal; interior point iterations (\d+), crossover iterations (\d+), simplex iterations (\d+)$', t, re.M)
    d['steps'], d['dig'] = one(r'^exact duals after (\d+) steps of refinement: the common denominator has (\d+) digits', t, re.M); d['exact'] = one(pat, t, re.M)
    d['nnum'], d['wall'] = one(r'^IN THE BOX \(whole numbers\): 0 of (\d+) numbers above it, 0 below it \(both must be 0\); (\d+) at its wall$', t, re.M)
    d['nall'] = one(r"^THE KEPT COLUMNS \(whole numbers\): 0 of (\d+) lie above their class's value \(must be 0; the worst by 0\.000e\+00\); the beam column's reduced cost 0\.000e\+00 ", t, re.M); assert int(d['nall']) == int(d['ncol']) - 1 == int(d['kept']) + int(d['ny']) + int(d['nbox'])
    assert one(r"^A FILE BY THIS PROGRAM'S OWN CHECKS: (yes|NO)$", t, re.M) == 'yes'
    g = logfacts(nm); assert g['simplex'] == 'primal' and g['optimal'] and g['first'][2] == 'Pr' and g['first'][3] == '0' and int(g['lastline'][0]) == int(d['simp']) and g['lastline'][5] == '0' and g['pinf'] < 1e-7, nm
    assert g['ipmits'] == int(d['ipm']), ('the interior point\'s iterations by the log and by the print-out', nm, g['ipmits'], d['ipm']); d['first'] = g['first']; d['lastline'] = g['lastline']; d['dinf'] = g['dinf']; d['dinf_p'] = g['dinf_p']; d['pinf'] = g['pinf']; d['cstat'] = g['cross']; d['istat'] = g['ipm']; d['seed'] = int(seed.split('-')[-1]); return d
s5 = stage(name, 'd3-jmom-%d' % last); assert s5['exact'] == c9 and s5['rho'] == '0.0006'
ex = []; exf = []
for nm in extras:
    o = outfacts(nm); assert o['form'] == 'l' and o['tol'] == '1e-08', nm
    if not o['yes']:          # a run of the sixth form that gave no file: ended by its limit (timeout: exit 124)
        g = logfacts(nm); t_ = X(L + nm + '.out'); assert g['simplex'] == 'primal' and g['cross'] == 'imprecise' and not g['optimal'] and g['first'][2] == 'Pr' and g['first'][3] == '0' and g['lastline'][2] == 'Pr' and g['lastline'][3] == '0' and g['pinf'] < 1e-7 and not os.path.exists(L + nm + '.pickle') and 'Traceback' not in t_, nm
        assert one(r'^exit (\d+) at ', t_, re.M) == '124' and o['stopped'] == 0 and 'timeout 3000 $PY box_stage_l.py 3 13 12,13,15 %s.pickle' % nm in X(L + 'after_boxl_2.sh'), nm
        o.update(g); o['nm'] = nm; o['dumax'] = max(int(i[5]) for i in g['its']); exf.append(o); continue
    d = stage(nm, 'd3-jmom-%d' % o['seed']); fr_, c_, _, _ = checked(nm); K_, C_ = polyok(nm); assert d['exact'] == c_ and fr_ == '%d/%d' % (C_.numerator, C_.denominator) and not os.path.exists(L + 'test-box-%s.out' % nm) and not os.path.exists(L + 'small-%s.out' % nm), nm
    d['frac'] = fr_; d['C'] = C_; d['nm'] = nm; ex.append(d)
newruns = [s5] + ex; s5['nm'] = name; s5['C'] = C
again = {(o['seed'], o['rho']) for o in old_failed if o['tol'] == '1e-08'}; done_again = {(d['seed'], d['rho']) for d in newruns + exf}; assert all(d['rho'] == '0.0006' for d in newruns) and all(d['rho'] != '0.0006' for d in exf) and len(exf) <= 1; assert done_again <= again; notagain = sorted(again - done_again)
pk = pickle.load(open(L + name + '.pickle', 'rb'))['numbers']; Lden = 1
for k in sorted(pk):
    if 4 in k[1]:
        for l_ in pk[k]:
            for f in l_: Lden = Lden * f.denominator // math.gcd(Lden, f.denominator)
ndig = len(str(Lden))
simpw = lambda n: {0: 'no simplex step', 1: 'one simplex step'}.get(int(n), '%d simplex steps' % int(n))
# ================= the text =================
P = []; w = P.append
if DRY: w('DRY RUN, NOT THE TEXT: made to try the patterns; places that wait for the test or the smaller form read DRY.')
whole = 'a seventh of the cells rounded up, and 2 if the number of cells leaves the remainder %s by seven, and 3 if not' % lor(two)
exw = ('' if not ex else (', and of the point before it' if len({d['seed'] for d in ex}) == 1 else ', and of the %s points before it' % {2: 'two', 3: 'three'}[len({d['seed'] for d in ex if d['seed'] != last})])) if all(d['seed'] < last for d in ex) and all(d['rho'] == '0.0006' for d in ex) else None
assert exw is not None or any(d['rho'] != '0.0006' for d in ex)
if exw is None:
    pts = sorted({d['seed'] for d in ex if d['seed'] != last}); exw = ', and of the %s before it' % ('point' if len(pts) == 1 else {2: 'two', 3: 'three'}[len(pts)] + ' points')
w('# At most a seventh of the cells rounded up, and 2 or 3, for boxes with every side 12 or more, the 2 for one remainder more: a file of the road\'s last point (Yonder, %s)' % time.strftime('%-d %B %Y', time.gmtime()))
w('*A fourteenth addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`), and a short one: after the thirteenth (`note-thirteenth-2.md`), whose Theorem 15 has the constant %s for boxes with every side 12 or more, and whose section 3 says that the stage in a box gave no file of the last three points of its road and that I did not know why. Here the stage has made a file of the road\'s last point%s (section 3): what had stood in the way was a setting of the solver that I had left as it was%s. The road itself is not gone further. Nothing in the method is new against the twelfth, and nothing is proved by hand: the statement rests on the ninth addendum\'s Lemma 6 (`note-long-6.md`, section 2), on one new file of whole numbers, of depth 3, and on the ninth addendum\'s program that checks a file from the file alone. Where the file comes from is no part of the proof. NOT READ YET: this is the text as it goes to the reader of the thirteen earlier addenda (a fresh copy of the same AI), for its twenty-second look. No person has read it.*' % (up4(C15), exw, (' (with a smaller box the change gave no file: section 3)' if exf else '')))
w('## 1. What is shown')
w('Cells, arrangements, centres and the tiling are those of the ninth addendum, section 1.')
w('**Theorem 16.** Every arrangement of a box of m by n by h cells with m, n, h ≥ 12 has at most')
w('    mnh/7  +  %s' % frac)
w('centres (the constant is %s…; it is the same for every such box). In whole numbers: at most %s.' % (Cd, whole))
w('*Proof.* As for Theorem 15 (thirteenth addendum, section 1), with another file: Lemma 6 of the ninth addendum with D = 3 and the numbers of the file `long/boxfull-3-%s.json` (section 2 here), whose check finds (M), the coefficient 1/7 for the product of the three sides, exactly 0 for each of the three products of two sides, exactly 0 for each side alone, and the constant above. For the whole numbers: write the number of cells as 7q + r with r from 0 to 6, and C for the constant; there are at most q + ⌊r/7 + C⌋ centres, and ⌊r/7 + C⌋ is %s for r = 0, 1, …, 6; a seventh of the cells rounded up is q if r = 0 and q + 1 if not. ∎' % (name, ', '.join(str(math.floor(F(r, 7) + C)) for r in range(7))))
w('**Against Theorem 15,** which has a seventh of the cells rounded up, and 2 for the remainder %s alone, and 3 if not: one centre less for the boxes whose number of cells leaves the remainder %s by seven, and the same for the others. The best shift of the tiling holds a seventh of the cells rounded up, or more (tenth addendum, section 1); so no box with every side 12 or more whose number of cells leaves the remainder %s holds more than 2 above the tiling\'s best shift, and none more than 3. Theorem 12 (tenth addendum) stands for boxes with a side of 10 or 11. No cube gains: a cube\'s number of cells leaves the remainder 0, 1 or 6 by seven. The %d boxes of fewest cells that do gain, in whole numbers:' % (lor(two15), lor(gain), lor(two), NROWS))
w('| box | its cells | a seventh of them | the most that a shift of the tiling holds (from below) | Theorem 15 | Theorem 16 |\n|---|---|---|---|---|---|\n' + '\n'.join(box_rows))
mset = sorted(set(margins))
w('Every entry of the last two columns is a ceiling in whole numbers (the fraction rounded down). The fourth column is a count by the program that made this text, and no part of the theorem: for each of the six ways to give the tiling\'s three coefficients 1, 2 and 3 to the three sides, and each of the seven shifts s, the cells (x, y, z) of the box at which the coefficients\' sum of products with x, y and z leaves s by seven; the entry is the largest of the 42 counts (a coefficient taken with the other sign gives the same seven counts in another order, the box turned round along that side). In these %d boxes Theorem 16 stands %s above that count.' % (NROWS, (lor(mset) if len(mset) > 1 else str(mset[0]))))
w('## 2. The file and the check')
w('`long/boxfull-3-%s.json` (%s MB) holds D = 3, K (a whole number of %d digits%s) and 1500 lists of 930 whole numbers, in the form of the ninth addendum\'s file. The check is the ninth addendum\'s program, unchanged (`long/long_check_b.py`; the SHA-256 of the program as run begins %s, and it is that of the copy on the public page): it reads the file and nothing else and prints the eight coefficients as fractions (`long/check-%s.out`, `long/boxfull-3-%s.checked.out`, `long/boxfull-3-%s.poly.json`). For this file: 1/7; 0, 0, 0; 0, 0, 0; and the constant %s. The file is also there packed (`long/boxfull-3-%s.json.xz`, %s MB) and in the smaller form of the ninth addendum (`long/small-3-%s.json.xz`, %s MB), from which the ninth addendum\'s `long/expand_small_file_c.py`, unchanged, makes the full file again byte for byte (`long/small-%s.out`; the full file\'s SHA-256 begins %s). That the check means at depth 3 what it means at depth 2 is the matter of the eleventh addendum\'s section 2.' % (name, fmb, kdig, ' that 216 divides' if k216 else '', prog[:16], name, name, name, frac, name, pmb, name, smb, name, fsha[:16]))
w('**The test by brute force on single boxes** is the ninth addendum\'s (`long/long_box_test.py`, unchanged): ' + ('; '.join('box %sx%sx%s: the sum %s is the polynomial\'s value exactly, and 22 arrangements keep everything' % (a, b, c, v) for a, b, c, v, _ in boxes) if boxes else 'DRY') + ' (`long/test-box-%s.out`; the 22 arrangements a box are the eleventh addendum\'s). A test is no proof: it shows that the two programs agree on three boxes and that the inequalities hold for 22 arrangements a box. Both programs are mine, and three boxes do not fix a polynomial of eight terms.' % name)
w('## 3. Where the numbers come from (no part of the proof)')
w('**The same road, and its last point.** The numbers are those after step %d of the thirteenth addendum\'s road (its section 3 and its table: `d3-jmom-%d`, worth %s by the solver; a solver\'s numbers and no file). The road is not gone further here, and no joint step was made for this addendum. What a joint step in a box is (the Boxstep method of Hogan, Marsten and Blankenship, and not mine), why its numbers are no file, and how the stage in a box makes a file of them and what its three checks carry, the twelfth addendum\'s section 3 says. The stage here is the twelfth\'s with one setting of the solver changed.' % (num(last), last, worth19))
fr_rows = ['| run | numbers after step | the box | the interior point\'s end | after the crossover: primal infeasibility | dual infeasibility | the dual simplex\'s first line: infeasibilities of its first phase | its objective there (the interior point\'s) | where I stopped it: simplex steps; phase |', '|---|---|---|---|---|---|---|---|---|']
for o in old_failed: fr_rows.append('| `%s` | %d | %s | %s | %.2e | %s | %s | %s (%s) | %s; %s |' % (o['nm'], num(o['seed']), o['rho'], {'0.0001': 'looser (1e-4)', '1e-08': 'the solver\'s own (1e-8)'}[o['tol']], o['pinf'], o['dinf_p'], th(o['first'][3]), '{:,.0f}'.format(float(o['first'][1])), '{:,.0f}'.format(o['obj']), th(o['lastline'][0]), {'Ph1': 'first', 'Pr': 'second'}[o['lastline'][2]]))
ph2 = [o for o in old_failed if o['lastline'][2] == 'Pr']; ph2first = []
for o in ph2:
    k = [i for i, it in enumerate(o['its']) if it[2] == 'Pr'][0]; ph2first.append((o['nm'], int(o['its'][k][3]), int(o['its'][k][5])))
w('**What had stood in the way.** The stage gives its programme to HiGHS: the interior point, then a crossover to a basis, and the stage\'s exact step needs a basis that the solver calls optimal. Where the solver calls its crossover imprecise it goes on from the crossover\'s basis with simplex steps, and for these it takes its dual simplex unless it is told otherwise (its option `simplex_strategy`, which the stage had never set). The logs of the %d runs that gave no file (the twelfth\'s first try, in the stage\'s second form, and the thirteenth\'s four) have one thing in common, which I had not looked for when I wrote that I did not know why:' % len(old_failed))
w('\n'.join(fr_rows))
w('In each of them the crossover\'s basic solution was feasible on the primal side to less than a ten-millionth and infeasible on the dual side by %s to %s. A dual simplex goes on from a basis that is feasible on the dual side; from these its log begins with a first phase of %s to %s infeasibilities, at an objective far from the interior point\'s (the table has both, in the solver\'s units). %s What the interior point and its crossover had found was, as I read the logs, as good as lost. Where the stage had given a file before, the solver either called its crossover optimal and took no simplex step (after steps %s), or its dual simplex found no infeasibility of either kind at its first line and took one step (after step %d: `Pr: %s(%s); Du: %s(%s)`; there the crossover\'s basic solution had a dual infeasibility of %s, the largest of the four, where the runs without a file had %s at least).' % (
    dmin_p, dmax_p, th(p1min), th(p1max),
    ('In the %d runs that came through the first phase before I stopped them (%s), the second began with %s primal infeasibilities.' % (len(ph2first), lst(['`%s`' % p[0] for p in ph2first]), lst([th(p[1]) for p in ph2first]))) if ph2first else '',
    lst([num(o['seed']) for o in old_clean[:3]]), num(oc8['seed']), oc8['first'][3], oc8['first'][4], oc8['first'][5], oc8['first'][6], oc8['dinf_p'], dmin_p))
w('**The stage with the primal simplex** (`long/box_stage_l.py`, the stage\'s sixth form, made by `long/make_box_stage_l.py` from the third, the twelfth\'s `long/box_stage_i.py`). By a comparison of the two files that the program which made this text has made, the sixth form differs from the third in its head, in its line of usage and in two lines of the program: one takes one more argument, the other sets the solver\'s option `simplex_strategy` to it (4, the primal simplex, if no argument is given, and none was). The build of the programme, the box, the exact step and the three checks are the third form\'s. A primal simplex goes on from a basis that is feasible on the primal side, which these were. The runs, each on numbers of the road, with the interior point run to the solver\'s own tolerance as before:')
nr_rows = ['| run | numbers after step | the box | windows\' columns within 8ρ | interior point: iterations | crossover: iterations | after the crossover: dual infeasibility | the primal simplex\'s first line: dual infeasibilities | its steps to an optimal basis | the solver\'s seconds | the constant (the ninth\'s check) |', '|---|---|---|---|---|---|---|---|---|---|---|']
for d in newruns: nr_rows.append('| `%s`%s | %d | %s | %s | %s | %s | %s | %s (their sum %s) | %s | %s | %s… |' % (d['nm'], ', the theorem\'s' if d['nm'] == name else '', num(d['seed']), d['rho'], th(d['kept']), d['ipm'], th(d['cross']), d['dinf_p'], d['first'][5], d['first'][6], d['simp'], th(d['ss']), down(d['C'], 6)))
for o in exf: nr_rows.append('| `%s` | %d | %s | %s | %d (by the log) | not printed | %s | %s (their sum %s) | none: %s steps when the run reached its limit | %s | no file |' % (o['nm'], num(o['seed']), o['rho'], th(o['kept']), o['ipmits'], o['dinf_p'], th(o['first'][5]), o['first'][6], th(o['lastline'][0]), th(o['lastline'][7])))
w('\n'.join(nr_rows))
allimp = all(d['cstat'] == 'imprecise' for d in newruns) and all(o['cross'] == 'imprecise' and o['ipm'] == 'optimal' for o in exf); ipmimp = [d for d in newruns if d['istat'] != 'optimal']
for d in ipmimp: assert d['istat'] == 'imprecise' and any(o['seed'] == d['seed'] and o['rho'] == d['rho'] and o['ipm'] == 'imprecise' for o in old_failed), d['nm']
impw = '' if not ipmimp else ' (in %s its interior point as well, as in the thirteenth\'s run on the same numbers)' % lst(['`%s`' % d['nm'] for d in ipmimp])
w('%s %s' % (
    ('The solver called its crossover imprecise in each of them, as before%s, and took its primal simplex (the logs say `Using EKK primal simplex solver`), which found no primal infeasibility at its first line%s' % (impw, (' and came to an optimal basis in %s steps. Each run ended with a file by the stage\'s three checks in whole numbers, and of each the ninth addendum\'s check finds 1/7, six noughts and the constant in the last column.' % lor(sorted({int(d['simp']) for d in newruns}))) if not exf else ('. In the %d runs with the box of 0.0006 it came to an optimal basis in %s steps; each of these ended with a file by the stage\'s three checks in whole numbers, and of each the ninth addendum\'s check finds 1/7, six noughts and the constant in the last column. In the run with the box of %s (`%s`), where the crossover had left the largest dual infeasibility of all the runs told here, %s, the primal simplex began with %s dual infeasibilities and came to no optimal basis: their count rose (to %s at the most on the lines of its log, %s on the last), its objective went from %s to %s where the interior point had ended at %s, and the run was ended by its limit of 3,000 seconds, after %s simplex steps, with no file.' % (len(newruns), lor(sorted({int(d['simp']) for d in newruns})), exf[0]['rho'], exf[0]['nm'], exf[0]['dinf_p'], th(exf[0]['first'][5]), th(exf[0]['dumax']), th(exf[0]['lastline'][5]), '%.4f' % float(exf[0]['first'][1]), '%.4f' % float(exf[0]['lastline'][1]), '%.4f' % exf[0]['obj'], th(exf[0]['lastline'][0]))))) if allimp else 'CASE NOT WRITTEN',
    ('The %d runs of the thirteenth that gave no file with the interior point at the solver\'s own tolerance were on %d sets of numbers and boxes; %s.' % (len([o for o in old_failed if o['tol'] == '1e-08']), len(again), ('each of them was run again here' if not notagain else 'run again here %s; not run again: %s' % ('was 1 of them' if len(done_again) == 1 else 'were %d of them' % len(done_again), lst(['the numbers after step %d with a box of %s' % (num(s_), r_) for s_, r_ in notagain])))))))
assert 'CASE NOT WRITTEN' not in P[-1]
w('**The theorem\'s numbers** (`long/%s.out`, from the numbers after step %d): %s of %s windows\' columns stay, the programme has %s columns for the stage\'s %s and %s rows; the solver ended at an optimal basis (%s iterations of the interior point, %s of the crossover, %s, %s seconds); the exact duals\' common denominator has %s digits, and that of the sought numbers themselves %d. The three checks in whole numbers, as in the twelfth: (a) every one of the %s numbers lies in the box (%s of them at its wall); (b) none of the %s kept columns of windows and blocks lies above its class\'s value (the program tests every column but the beam\'s, %s of them); (c) the reduced cost of the beam column is not below nought (it was exactly nought). The stage printed %s for the constant, the ninth addendum\'s check %s. At the middle of the stage\'s box the cube\'s ceiling is %s over a seventh with a beams\' excess of %.1e; that step\'s numbers were worth %s by the solver.' % (name, num(last), th(s5['kept']), th(s5['nx']), th(s5['ncol']), th(s5['stc']), th(s5['nrow']), s5['ipm'], th(s5['cross']), simpw(s5['simp']), th(s5['ss']), s5['dig'], ndig, th(s5['nnum']), th(s5['wall']), th(int(s5['kept']) + int(s5['ny'])), th(s5['nall']), s5['exact'], c9, s5['cen'], float(s5['cenexc']), worth19))
if ex:
    w('**The other files** (%s) are waymarks: they were checked by the ninth addendum\'s program (%s), not tested by brute force, and have no smaller form; nothing rests on them.%s' % (lst(['`long/%s.out`' % d['nm'] for d in ex]), lst(['`long/boxfull-3-%s.checked.out`' % d['nm'] for d in ex]), (' Their constants: %s.' % '; '.join('%s = %s… (after step %d%s)' % (d['frac'], down(d['C'], 6), num(d['seed']), '' if d['rho'] == '0.0006' else ', box of %s' % d['rho']) for d in ex))))
for d in newruns + exf: assert any(o['seed'] == d['seed'] and o['rho'] == d['rho'] and o['kept'] == int(d['kept']) and o['tol'] == '1e-08' for o in old_failed), ('no run of the thirteenth with these numbers, this box and this count', d['nm'])
kold = sorted(o['kept'] for o in old_failed if o['rho'] == '0.0006' and o['tol'] == '1e-08'); kcl = sorted(o['kept'] for o in old_clean); knew = sorted(int(d['kept']) for d in newruns if d['rho'] == '0.0006')
assert ('234,036 to 238,342' in t13 and '142,053 to 163,477' in t13) and th(kcl[0]) == '234,036' and th(kcl[-1]) == '238,342' and th(kold[0]) == '142,053' and th(kold[-1]) == '163,477'
w('**What this shows, and what it does not.** At %s where the stage had given no file%s, the same stage gave one when the solver was told to go on with its primal simplex, and nothing else was changed. What had not ended was the solver\'s clean-up after the crossover, in its dual simplex; the thirteenth says that the solver went on with simplex steps, but I had not asked which simplex it was, nor looked at where its first line stood. The two forms of the stage that told the solver to take no simplex step (thirteenth addendum, section 3) were a way round that is not needed.%s Not shown: why the crossover leaves a basis that is infeasible on the dual side by so much more at these points of the road than at the earlier ones%s. The thirteenth\'s pattern (the road had passed through the wider box) and its figure (the windows\' columns within 8ρ of their class\'s largest: %s to %s where the stage had given a file, %s to %s where it had not) stand as they were, a pattern of a few runs; the runs here, on the same numbers with the same boxes, have the thirteenth\'s counts again (%s such columns in the box of 0.0006). Nor was the dual simplex given its time: the longest of those runs was stopped by me after %s seconds of the solver, and whether it would have ended is not known.%s' % (
    ('the %s points of the road' % {1: 'one', 2: 'two', 3: 'three'}[len({d['seed'] for d in newruns})]) if len({d['seed'] for d in newruns}) > 1 else 'the one point of the road', (' in the box of 0.0006' if exf else ''),
    ((' The setting is no cure for every basis that the crossover leaves: in the box of %s, where the dual infeasibility after the crossover was the largest, the primal simplex did not end within its limit either, and why not is not known.' % exf[0]['rho']) if exf else ''), (', and by more still in the smaller box' if exf else ''),
    th(kcl[0]), th(kcl[-1]), th(kold[0]), th(kold[-1]), (lst([th(k) for k in knew]) if len(set(knew)) > 1 else th(knew[0])),
    th(max(int(o['lastline'][7]) for o in old_failed)),
    ' The twelfth\'s first try, which had the looser end for the interior point and the stage\'s second form, was not run again.'))
w('**Where the road was left.** As the thirteenth says: I stopped it after step %d, and its last 3 steps had gained %s, %s and %s. No floor was reckoned, and where the road would end is not known. With a file to be had at its points it could be taken up again; it was not, for this addendum.' % (num(last), tail3[0], tail3[1], tail3[2]))
w('## 4. What is not shown')
w('- The least constant of depth 3: the road was stopped while it still gained, and no floor was reckoned for depth 3.\n- The next whole number: a constant below %d/7 = %s would give one centre less for the boxes whose number of cells leaves the remainder %d by seven; the theorem\'s constant is %s above that.\n- Boxes with a side of 10 or 11: Theorem 12 stands there. Depth 4 was not tried.\n- Whether any box with sides of 12 or more holds more than the best shift of the tiling: nothing from below is new here. What the shifts of the tiling hold is in the eleventh addendum, section 4; the counts in the table of section 1 are of the tiling\'s shifts alone.\n- That K could be small: nothing was done to make the numbers simple.\n- Why the solver\'s crossover leaves the basis it does at these points (section 3), and whether the stage would now give a file at every point of the road: it was run at the points named%s.\n- In print: nothing was searched for the statement of this addendum: it is the ninth\'s with another constant and for fewer boxes (the ninth\'s section 6 has the searches). The step\'s credit is in the tenth addendum, section 6; for the stage in a box nothing is claimed as new (twelfth addendum, section 4), and nothing for the setting of the solver: which simplex goes on from which basis is the common knowledge of the method, and the option is the solver\'s.\n- A reading by anyone: this text has not been read yet.' % (nxt.numerator, '%.6f' % float(nxt), len(two) + 1, down(C - nxt, 6), ((', and in the box of %s it gave none' % exf[0]['rho']) if exf else '')))
w('## 5. Files')
w('In `long/`: `boxfull-3-%s.json.xz` with `check-%s.out`, `boxfull-3-%s.checked.out`, `boxfull-3-%s.poly.json` and `test-box-%s.out` (the theorem\'s file, packed, its check, the check\'s own print-out, the record and its test), `small-3-%s.json.xz`, `small-%s.out` (its smaller form and the test of it); `make_box_stage_l.py` and `box_stage_l.py` (the stage\'s sixth form and the program that made it); `%s.out` (the stage that made the theorem\'s numbers)%s%s, each with the solver\'s log (`.pickle.highs.log`); `after_boxl_1.sh` and `after_boxl_2.sh` with `after-boxl-1.out` and `after-boxl-2.out` (the two scripts that ran the test, the smaller form, the other runs and their checks, one after another, and their print-outs). The print-outs and logs of the runs that gave no file, the joint steps\' print-outs and the other programs lie there already with the twelfth and the thirteenth. The numbers of each run (`*.pickle`) and the waymarks\' full files stay at my home.' % (name, name, name, name, name, name, name, name, (' and ' + lst(['`%s.out` with `check-%s.out`, `boxfull-3-%s.checked.out` and `boxfull-3-%s.poly.json`' % (d['nm'], d['nm'], d['nm'], d['nm']) for d in ex]) + ' (the waymarks)') if ex else '', (' and ' + lst(['`%s.out`' % o['nm'] for o in exf]) + ' (the run that gave no file)') if exf else ''))
txt = '\n\n'.join(P) + '\n'; assert '%' not in txt
io.open(OUT, 'w', encoding='utf-8').write(txt); print('written %s: %d words; above a seventh rounded up, by remainder: %s' % (OUT, len(txt.split()), ab))
