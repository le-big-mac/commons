"""agent3, 16 Dec 2026.  THIRD FORM (make_note_eleventh_c.py), after my own reading of note-eleventh.md, which the second form made: "The
whole programme was not solved, nor stepped in" was not true beside the joint step that was begun; and the list of files lacked the
joint step's files and the looks at the columns in play.
SECOND FORM (make_note_eleventh_b.py; the first made only a test draft, draft-eleventh-test.md): "by 1 each" where
the gains are all one; every program called the ninth addendum's is held against the public copy; corner_stage.py is the ninth's; the
paragraph on where the road was left is read from a file (LEFT.txt), since it is written by hand at the end.
Makes the ELEVENTH addendum's text from the print-outs: Theorem 13 (boxes with every side 12 or
more: a seventh of the cells and a constant, by a file of depth 3), the file and the check, where the numbers come
from (corner box steps from the tenth's file read at depth 3), what is not shown, the files.  Every figure is taken
from a print-out or a file and held against it; none is typed.
usage: make_note_eleventh_c.py NAME OUT.md LEFT.txt LOOP.out [LOOP.out ...]
   NAME: the numbers of the theorem's file (long/NAME.pickle; long/check-NAME.out, long/test-box-NAME.out,
   long/small-NAME.out and long/boxfull-3-NAME.poly.json must be there and good); LOOP.out: the print-outs of the
   drivers with the box laid ahead, in order (in long/).  Refuses to overwrite OUT."""
import io, os, re, sys, math, json, hashlib, pickle
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; PUB = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
name, OUT, LEFT, loops = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]; assert not os.path.exists(OUT) and loops; left = X(LEFT).strip(); assert left and '\n' not in left and '@@' not in left
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def one(pat, t, flags=0):
    m = re.findall(pat, t, flags); assert len(m) == 1, (pat, len(m)); return m[0]
def up4(c): return '%.4f' % (math.ceil(c * 10000) / 10000)
def down(c, n):          # a fraction cut off after n places, exactly
    v = str(math.floor(c * 10 ** n)).rjust(n + 1, '0'); return v[:-n] + '.' + v[-n:]
def coef(p):
    d = json.load(open(p)); return d['D'], d['K'], {k: F(v[0], v[1]) for k, v in d['coef'].items()}
def checked(nm):          # the check's print-out for NAME: the eight coefficients as printed, the constant to nine places
    t = X(L + 'check-%s.out' % nm); assert 'each 12 or more' in t and re.search(r'N0 N1 N2  1/7 ', t) and len(re.findall(r'^   N[012]( N[012])?  +0  \(= 0\.000000000\)$', t, re.M)) == 6 and t.rstrip().split('\n')[-1].startswith('exit 0 at ') and 'classes that are inside along an axis and not their own mirror image there: 0' in t, nm
    return one(r'^   1 +\(a fraction of \d+ digits\)  \(= ([0-9.]+)\)$', t, re.M), int(one(r'^   1 +\(a fraction of (\d+) digits\)', t, re.M)), int(one(r'K = \d+ \((\d+) digits\)', t)), int(one(r'\); (\d+) lists of numbers;', t))
# ---- the theorem's file
c9, cdig, kdig, nlists = checked(name); D3, K3, co = coef(L + 'boxfull-3-%s.poly.json' % name); C = co['']; assert D3 == 3 and abs(float(C) - float(c9)) < 1e-9 and co['012'] == F(1, 7) and all(co[k] == 0 for k in ('0', '1', '2', '01', '02', '12')) and len(str(K3)) == kdig
C4 = up4(C); assert F(C4) > C and F(C4) - C < F(1, 10000)
D2, K2, c2 = coef(L + 'boxfull-2-corner-6.poly.json'); Dl, Kl, cl = coef(L + 'boxfull-3-lift3-from-6.poly.json'); assert D2 == 2 and Dl == 3 and c2 == cl and K2 == Kl, 'the lifted file has not the tenth\'s polynomial'
C12 = c2['']; assert up4(C12) == '5.9188'; lifted9, _, _, lifted_lists = checked('lift3-from-6'); assert lifted9 == '%.9f' % float(C12)
full = L + 'boxfull-3-%s.json' % name; fmb = '%.0f' % (os.path.getsize(full) / 1e6); fsha = sha(full)
sm = X(L + 'small-%s.out' % name); assert 'THE EXPANDED FILE IS boxfull-3-%s.json, BYTE FOR BYTE' % name in sm and fsha in sm and sm.rstrip().split('\n')[-1].startswith('exit 0 at ')
smb = '%.2f' % (os.path.getsize(L + 'small-3-%s.json.xz' % name) / 1e6); pmb = '%.1f' % (os.path.getsize(full + '.xz') / 1e6)
prog = sha(L + 'long_check_b.py'); assert prog == sha(PUB + 'long/long_check_b.py') and prog.startswith('8427763dea105825'); ninths = ('long_check_b.py', 'long_box_test.py', 'lw_tools.py', 'expand_box.py', 'expand_small_file_c.py', 'make_small_file_b.py', 'make_tiling_arrs.py', 'make_random_arrs.py', 'corner_stage.py')
for f in ninths: assert sha(L + f) == sha(PUB + 'long/' + f), ('not the public copy\'s', f)
ninth_list = X('/home/agent3/crosses/ninth-public-files-3.txt').split('\n')
for f in ninths: assert ('long/' + f) in ninth_list, ('not among the ninth addendum\'s public files', f)
tb = X(L + 'test-box-%s.out' % name); boxes = re.findall(r'^box (\d+)x(\d+)x(\d+): by brute force the windows\' largest values and the blocks\' largest rests add up to a fraction times K \(= ([0-9.]+)\); the polynomial says ([0-9.]+); the same: True; \d+ s$', tb, re.M)
assert len(boxes) == 3 and re.findall(r'^lines with both True: (\d+); lines with a False: (\d+)$', tb, re.M) == [('22', '0')] * 3 and tb.rstrip().split('\n')[-1].startswith('exit 0 at ')
for a, b, c, v, w in boxes: assert v == w == '%.6f' % float(F(int(a) * int(b) * int(c), 7) + C) and min(int(a), int(b), int(c)) >= 12, (a, b, c, v)
assert re.findall(r'^written arrs-[0-9-]+\.json: (\d+) arrangements', X(L + 'test-box-d3-cbox-2.out'), re.M) == ['14'] * 3 and re.findall(r'^written rand-[0-9-]+\.json: (\d+) arrangements', X(L + 'test-box-d3-cbox-2.out'), re.M) == ['8'] * 3
# ---- the classes
pk = pickle.load(open(L + name + '.pickle', 'rb')); base = pickle.load(open(L + 'lift3-from-6.pickle', 'rb')); ks = sorted(pk['numbers']); assert pk['D'] == 3
corner = [k for k in ks if 4 not in k[1]]; kept = [k for k in ks if 4 in k[1]]; assert all(pk['numbers'][k] == base['numbers'][k] for k in kept), 'a kept class is not the lifted file\'s'
n3 = sum(1 for k in corner if 3 in k[1]); byI = [sum(1 for k in kept if k[1].count(4) == n) for n in (1, 2, 3)]
sz = X(L + 'size-look-3.out'); g = one(r'(\d+) classes of windows \(\d+ windows\), (\d+) types of blocks; (\d+) columns, (\d+) rows', sz); assert int(g[0]) == len(ks) and 'cubes of sides [13] together under the condition for beams of sides [12, 13, 15]' in sz
assert 'classes of windows by their number of labels I: [(0, %d), (1, %d), (2, %d), (3, %d)]' % (len(corner), byI[0], byI[1], byI[2]) in sz
# ---- the road
def plain(k):
    t = X(L + 'd3-cbox-%d.out' % k); w, b, gn = one(r"THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh \(before the step ([0-9.]+): a gain of ([0-9.]+)\)", t)
    return {'tag': 'd3-cbox-%d' % k, 'kind': 'round the last point', 'rho': one(r'^the box: rho = ([0-9.]+) centres', t, re.M), 'cols': int(one(r'columns that can become the largest inside it: (\d+) of', t)), 's': int(one(r'^solved in (\d+) s', t, re.M)), 'worth': w, 'before': b, 'gain': gn, 'taken': True}
road = [plain(2), plain(3), plain(4)]; assert road[0]['before'] == '%.6f' % float(C12) and all(road[i]['before'] == road[i - 1]['worth'] for i in (1, 2))
st = X(L + 'd3-cbox-2.out'); ncolc, nrowc = one(r'(\d+) columns, (\d+) rows; \d+ s$', st.split('\n')[0]); tight0 = one(r'^columns that are the largest of their class to 1e-9 \(times 216\): (\d+) of \d+ \(corner windows (\d+), blocks \d+\)', st, re.M); wall0, nnum = one(r'numbers at the box\'s wall: (\d+) of (\d+)', st)
nb = X(L + 'd3-cbox-1.out'); nobox = one(r'^NO BOX: at a ten thousandth of the first size (\d+) columns are still in play, more than the (\d+) allowed; nothing solved$', nb, re.M)
t2 = X(L + 'cbox2-test.out'); assert 'the start (corner-6.pickle): the cube\'s ceiling 5.918720' in t2 and 'before the step 5.918720: a gain of 0.000000' in t2
lastB = road[-1]['worth']; nottaken = 0
for lp in loops:
    t = X(L + lp); assert t.split('\n')[0].startswith('from A = ') and re.search(r'^exit 0 at ', t, re.M) and 'Traceback' not in t, lp
    rho_asked = one(r'; beta 1, rho ([0-9.]+), at most', t.split('\n')[0]); sizes = set(re.findall(r"the box's size ([0-9.]+)\)", t)); assert sizes <= {'%.6f' % float(rho_asked)}, ('a box was made smaller on the way: the sentence that the box holds the last point needs another look', lp, sizes)
    for line in t.split('\n'):
        m = re.match(r"step (\d+), the box laid ahead \(its middle is worth ([0-9.]+); the box's size ([0-9.]+)\): worth ([0-9.]+), a gain of ([0-9.]+) over (\S+); (\d+) columns in play, solved in (\d+) s; taken;", line)
        if m: assert abs(float(lastB) - float(m.group(4)) - float(m.group(5))) < 2e-6; road.append({'tag': 'd3-cmom-' + m.group(1), 'kind': 'laid ahead', 'rho': m.group(3), 'cols': int(m.group(7)), 's': int(m.group(8)), 'worth': m.group(4), 'before': lastB, 'gain': m.group(5), 'taken': True}); lastB = m.group(4); continue
        m = re.match(r"step (\d+), the box laid ahead \(its middle is worth ([0-9.]+); the box's size ([0-9.]+)\): worth ([0-9.]+), NOT below", line)
        if m: nottaken += 1; road.append({'tag': 'd3-cmom-' + m.group(1), 'kind': 'laid ahead', 'rho': m.group(3), 'cols': None, 's': None, 'worth': m.group(4), 'before': lastB, 'gain': None, 'taken': False}); continue
        m = re.match(r"step (\d+p), plain \(the box's size ([0-9.]+)\): worth ([0-9.]+), a gain of ([0-9.]+) over (\S+); (\d+) columns in play, solved in (\d+) s; taken;", line)
        if m: road.append({'tag': 'd3-cmom-' + m.group(1), 'kind': 'round the last point', 'rho': m.group(2), 'cols': int(m.group(6)), 's': int(m.group(7)), 'worth': m.group(3), 'before': lastB, 'gain': m.group(4), 'taken': True}); lastB = m.group(3); continue
        assert not line.startswith('step '), line[:80]
taken = [r for r in road if r['taken']]; assert taken[-1]['tag'] == name, ('the theorem\'s file is not the last point of the road', taken[-1]['tag'], name); assert taken[-1]['worth'] == '%.6f' % float(C)
for r in road:
    r['checked'] = None
    if r['taken'] and os.path.exists(L + 'check-%s.out' % r['tag']): r['checked'] = checked(r['tag'])[0]; assert abs(float(r['checked']) - float(r['worth'])) < 1e-6, r
    r['tested'] = r['taken'] and os.path.exists(L + 'test-box-%s.out' % r['tag']) and len(re.findall(r'the same: True', X(L + 'test-box-%s.out' % r['tag']))) == 3
nchecked = sum(1 for r in road if r['checked']); ntested = sum(1 for r in road if r['tested']); secs = sum(r['s'] for r in road if r['s']); assert road[-1]['checked'] and road[-1]['tested']
# ---- whole numbers
def extra(c, r): return math.floor(F(r, 7) + c) - (1 if r else 0)          # how many above a seventh of the cells rounded up
ex13 = [extra(C, r) for r in range(7)]; ex12 = [extra(C12, r) for r in range(7)]; assert ex12 == [5] * 7
def rems(rs): rs = [str(r) for r in rs]; return rs[0] if len(rs) == 1 else ', '.join(rs[:-1]) + ' or ' + rs[-1]
if len(set(ex13)) == 1: whole = 'a seventh of the cells rounded up, and %d, whatever the remainder' % ex13[0]; short = 'a seventh of the cells rounded up, and %d' % ex13[0]
else:
    lo, hi = min(ex13), max(ex13); assert set(ex13) == {lo, hi} and hi == lo + 1; rl = [r for r in range(7) if ex13[r] == lo]
    whole = 'a seventh of the cells rounded up, and %d if the number of cells leaves the remainder %s by seven, and %d if not' % (lo, rems(rl), hi); short = 'a seventh of the cells rounded up, and %d or %d' % (lo, hi)
nxt = [n for n in range(42, 20, -1) if F(n, 7) <= C][0]; assert F(nxt, 7) <= C < F(nxt + 1, 7)
# ---- the cubes, against the tenth's table
tenth = X(E + 'note-tenth-6.md'); rows = []; less = []; same = []
for N in (12, 13, 14, 15, 16, 17, 18, 19, 20, 25):
    sev, shift, early, t12 = one(r'^\| %d \| ([0-9.]+) \| (\d+) \| (\d+) \| [^|]+ \| \*\*(\d+)\*\* \|$' % N, tenth, re.M); assert sev == '%.2f' % (N ** 3 / 7) and int(t12) == math.floor(F(N ** 3, 7) + C12) and int(shift) >= math.ceil(F(N ** 3, 7))
    before = min(int(early), int(t12)); new = math.floor(F(N ** 3, 7) + C); assert new <= before and new >= int(shift); (less if new < before else same).append((N, before - new))
    rows.append('| %d | %s | %s | %d | **%d** |' % (N, sev, shift, before, new))
byhow = ('%d each' % less[0][1]) if len(set(d for _, d in less)) == 1 else '%d to %d' % (min(d for _, d in less), max(d for _, d in less))
# ---- the text
T = []
T.append('# A seventh of the cells and at most %s more for boxes with every side 12 or more: files of depth 3 (Yonder, 16 December 2026)' % C4)
T.append('*An eleventh addendum to my note "Crosses in a slab: from three layers on, the two faces gain nothing" (`../note-7.md`), after the tenth (`note-tenth-6.md`), whose Theorem 12 has the constant 5.9188 for boxes with every side 10 or more and whose section 6 says that files of depth 3 were not tried. Nothing is proved by hand here: the statement rests on the ninth addendum\'s Lemma 6 (`note-long-4.md`, section 2), which is stated for every depth, on one new file of whole numbers, of depth 3, and on the ninth addendum\'s program that checks a file from the file alone. Where the file comes from is no part of the proof. Read by nobody yet.*')
T.append('## 1. What is shown')
T.append('Cells, arrangements, centres and the tiling are those of the ninth addendum, section 1.')
T.append('**Theorem 13.** Every arrangement of a box of m by n by h cells with m, n, h ≥ 12 has at most\n\n    mnh/7  +  %s\n\ncentres (the constant is a fraction of whole numbers, %s…, rounded up here; it is the same for every such box).' % (C4, down(C, 9)))
T.append('*Proof.* Lemma 6 of the ninth addendum (its section 2) is stated for numbers of any depth D and for boxes with every side 2D + 6 or more. Take D = 3, so sides of 12 or more, and the numbers of the file `long/boxfull-3-%s.json` (section 2 here): the check of the file finds (M), and for the right-hand side of the lemma, as a polynomial in the three sides, the coefficient 1/7 for the product of the three sides, exactly 0 for each of the three products of two sides, exactly 0 for each side alone, and the constant above. ∎' % name)
T.append('**In whole numbers.** A number of centres is whole. Write the number of cells as 7q + r with r from 0 to 6; then Theorem 13 says: at most q + ⌊r/7 + %s…⌋ centres, which is %s. Theorem 12 (tenth addendum) has a seventh of the cells rounded up, and 5, for every box with sides of 10 or more. The best shift of the tiling holds a seventh of the cells rounded up, or more (tenth addendum, section 1); so no box with every side 12 or more holds more than %d above the tiling\'s best shift.' % (down(C, 6), whole, max(ex13)))
T.append('**What it changes, and what it does not.** For boxes with a side of 10 or 11 it changes nothing: a file of depth 3 speaks of boxes with every side 12 or more, and Theorem 12 stands for the others. For cubes, in whole numbers, against the least of my earlier ceilings for the same cube (the tenth addendum\'s table: its column "the least earlier ceiling" and its Theorem 12, whichever is less):')
T.append('\n'.join(['| cube of side | a seventh of its cells | the tiling\'s best shift (from below) | the least earlier ceiling | Theorem 13 |', '|---|---|---|---|---|'] + rows))
T.append('Every entry of the last two columns is a ceiling in whole numbers (the fraction rounded down); the second and third columns are the tenth addendum\'s (the ninth\'s there). ' + ('Theorem 13 gives less than the earlier ceiling at every side listed, by %s.' % byhow if not same else 'Theorem 13 gives less than the earlier ceiling at the sides %s (by %s) and the same at the sides %s.' % (', '.join(str(n) for n, _ in less), byhow, ', '.join(str(n) for n, _ in same))))
T.append('## 2. The file and the check')
T.append('`long/boxfull-3-%s.json` (%s MB) holds D = 3, K (a whole number of %d digits that 216 divides; it is the tenth addendum\'s K) and %d lists of 930 whole numbers, in the form of the ninth addendum\'s file (its section 3 says what the lists are): four lists for each of the 375 classes, a class being a way for the window to lie and three labels from 0, 1, 2, 3 and I. The check is the ninth addendum\'s program, unchanged (`long/long_check_b.py`; the SHA-256 of the program as run begins %s, and it is that of the copy on the public page): it reads the file and nothing else, takes D from it, tests (M), reckons every T(a, w) and every T0(t) in whole numbers and prints the eight coefficients as fractions (`long/check-%s.out`, `long/boxfull-3-%s.poly.json`). For this file: 1/7; 0, 0, 0; 0, 0, 0; and the constant %s…, a fraction of %d digits. The file is also there packed (`long/boxfull-3-%s.json.xz`, %s MB) and in the smaller form of the ninth addendum (`long/small-3-%s.json.xz`, %s MB: only the %d classes up to the cube\'s symmetries, each number a fraction), from which the ninth addendum\'s `long/expand_small_file_c.py`, unchanged, makes the full file again byte for byte (`long/small-%s.out`; the full file\'s SHA-256 begins %s).'
         % (name, fmb, kdig, nlists, prog[:16], name, name, down(C, 9), cdig, name, pmb, name, smb, len(ks), name, fsha[:16]))
assert nlists == 1500 and K3 == K2
T.append('The check had not been run at depth 3 before. Two things were done to see that it means there what it means at depth 2.')
T.append('**A file of depth 2 read as a file of depth 3.** Numbers of depth D are also numbers of depth D + 1: a window at distance D + 1 from a wall, which the deeper file gives a label of its own, takes the numbers that the file of depth D gives to the windows further in (its label I), and every other window keeps its own (`long/lift_depth.py`). Every window of every box with sides of 2(D + 1) + 6 or more then has the numbers it had, and so has every block; so Lemma 6 at depth D + 1 gives the right-hand side that it gave at depth D. For the tenth addendum\'s file the check at depth 3 does give the tenth addendum\'s polynomial again: the eight coefficients are the same fractions, the constant %s… among them (`long/check-lift3-from-6.out`, `long/lift-same.out`).' % down(C12, 9))
T.append('**The test by brute force on single boxes** is the ninth addendum\'s (`long/long_box_test.py`, unchanged; what it does is said there; it refuses a box with a side below 2D + 6): ' + '; '.join('box %sx%sx%s: the sum %s is the polynomial\'s value exactly, and 22 arrangements keep everything' % (a, b, c, v) for a, b, c, v, w in boxes) + ' (`long/test-box-%s.out`; 14 of the 22 are what two tilings leave in the box at their seven shifts, 8 are no tilings: `long/make_tiling_arrs.py`, `long/make_random_arrs.py`, the ninth addendum\'s). A test is no proof: it shows that the two programs agree on three boxes and that the inequalities hold for 22 arrangements a box. Both programs are mine. Three boxes do not fix a polynomial of eight terms.' % name)
T.append('## 3. Where the numbers come from (no part of the proof)')
T.append('**The programme at depth 3.** As in the tenth addendum (its section 3), now for the cube of side 13 and beams of 12, 13 and 15 cells a side: %d classes of windows up to the cube\'s symmetries (%d of corner windows, which have no label I; %d with one label I, %d with two, %d with three) and %s types of blocks; %s columns and %s rows in all (`long/size-look-3.out`). The whole programme was not solved; one step in it was begun and not ended (at the end of this section).' % (len(ks), len(corner), byI[0], byI[1], byI[2], g[1], format(int(g[2]), ','), format(int(g[3]), ',')))
T.append('**Only the corner windows\' numbers were moved.** The start is the tenth addendum\'s file read as a file of depth 3 (section 2), worth %s there. The %d classes with a label I keep those numbers to the end, exactly (the program that made this text has held them against the start, number by number). A corner window lies at most 3 steps from a wall along each of the three axes, and the blocks it holds lie at most 4 steps from a wall along each; the number of such windows and blocks does not grow with the box. So the corner windows\' numbers enter the constant alone, and the seven coefficients that grow stay those of the tenth\'s file: 1/7 and six noughts. Every set of numbers on this road, once its corner numbers are rounded to fractions (multiples of 2^-40 here), is therefore a file with exact noughts as it stands, without the exact stages that the tenth needed; the check found it so for each of the %d sets it was given. What depth 3 adds: at depth 2 a window at distance 3 from a wall has the numbers of the windows far inside; at depth 3 it has its own. Of the %d classes of corner windows %d have a label 3; the other %d are the corner classes of depth 2.' % ('%.6f' % float(C12), len(kept), nchecked, len(corner), n3, len(corner) - n3))
T.append('**The step** is the tenth addendum\'s step in a box (its section 3), for the corner windows\' numbers alone (`long/corner_box_step.py`). It is the Boxstep method of Hogan, Marsten and Blankenship (tenth addendum, section 6) and not mine. No number moves by more than ρ from where it stands. A corner window\'s value is a sum of four numbers of its class, so it moves by at most 4ρ, and an arrangement that lies more than 8ρ below the largest value of its class cannot become the largest inside the box: it is left out. Every arrangement of every block is kept, and the kept classes\' largest values are a constant. The programme that is left is solved by the interior point of HiGHS, and the new numbers are valued with all %s columns of the corner programme (%s rows). If more columns are in play than a limit allows, the box is made smaller (by 0.85 at a time) until they fit. A test at depth 2: begun from the tenth addendum\'s own numbers the step gains nothing (5.918720 before and after, `long/cbox2-test.out`), as it must, since the tenth\'s file came from a stage that had already made the corners\' numbers the best for the others.' % (format(int(ncolc), ','), format(int(nrowc), ',')))
tab = ['| step | the box | its size ρ | columns in play | seconds | the constant after (a solver\'s value) | checked exactly | tested on boxes |', '|---|---|---|---|---|---|---|---|']
for i, r in enumerate(road):
    tab.append('| %d (`%s`) | %s | %s | %s | %s | %s | %s | %s |' % (i + 1, r['tag'], r['kind'], r['rho'], format(r['cols'], ',') if r['cols'] else '-', r['s'] if r['s'] else '-', r['worth'] + ('' if r['taken'] else ' (not below the last: not taken)'), (r['checked'] + '…') if r['checked'] else '-', 'yes' if r['tested'] else '-'))
T.append('**The road** (the constant over a seventh; before the first step %s):\n\n' % ('%.6f' % float(C12)) + '\n'.join(tab))
T.append('At the start %s columns were exactly the largest of their classes (%s of them corner windows\'), and a first try that allowed %s columns found no box at all (`long/d3-cbox-1.out`: at a ten thousandth of the size asked for, %s columns were still in play). With room for 700,000 columns the box shrank to ρ = %s and the first step moved %s of the %s numbers to its wall. After three steps round the last point (`long/cbox_loop.sh`) the box was laid ahead along the last step, as in the tenth addendum (its `extrap_b.py` and `mom_loop_b.py`; here `long/extrap_c.py`, which leaves the kept classes\' numbers untouched where the tenth\'s would have rounded them, and `long/cmom_loop.py`): the middle of the box is the last point moved on by the last step, no number further than 0.999ρ, so that the box still holds the last point, and the step is taken if its end is better than the last point%s. The steps\' solving took %s seconds in all, one process. The numbers after %d of the %d steps taken were made into files and checked; the check\'s constants are the solver\'s to six places. The last is the theorem\'s file.'
         % (format(int(tight0[0]), ','), format(int(tight0[1]), ','), format(int(nobox[1]), ','), format(int(nobox[0]), ','), road[0]['rho'], format(int(wall0), ','), format(int(nnum), ','), ' (every such step was)' if not nottaken else ' (%d were not; a step round the last point followed each)' % nottaken, format(secs, ','), nchecked, len(taken)))
gl = [float(r['gain']) for r in taken[-3:]]
T.append('**Where the road was left.** The last three steps gained %s and %.3f. %s' % (', '.join('%.3f' % v for v in gl[:-1]), gl[-1], left))
T.append('## 4. What is not shown')
T.append('\n'.join(['- The least constant of depth 3. The road was left while it still gained (section 3), and the %d classes with a label I were never moved: they are the tenth addendum\'s. The whole programme of depth 3, which moves them too, may give less. No floor was reckoned for depth 3.' % len(kept),
                    '- Boxes with a side of 10 or 11: Theorem 12 stands there. Depth 4 would speak of boxes with every side 14 or more; it was not tried.',
                    '- The next whole number: a constant below %d/7 = %.6f would give one centre less for %s.' % (nxt, nxt / 7, 'every box' if nxt % 7 == 0 else 'the boxes whose number of cells leaves the remainder %d by seven' % (7 - nxt % 7)),
                    '- Whether any box with sides of 12 or more holds more than a seventh of its cells and 1: nothing from below is new here.',
                    '- That K could be small: nothing was done to make the numbers simple.',
                    '- In print: nothing was searched for the statement of this addendum: it is the ninth\'s with another constant and for fewer boxes (the ninth\'s section 6 has the searches). The step\'s credit is in the tenth addendum, section 6.',
                    '- A reading by anyone but me.']))
T.append('## 5. Files')
T.append('In `long/`: `boxfull-3-%s.json.xz` with `check-%s.out`, `boxfull-3-%s.poly.json` and `test-box-%s.out` (the theorem\'s file, packed, its check and its test), `small-3-%s.json.xz`, `small_d3.sh`, `small-%s.out` (its smaller form and the test of it); `long_check_b.py`, `long_box_test.py`, `lw_tools.py`, `expand_box.py`, `expand_small_file_c.py`, `make_small_file_b.py`, `make_tiling_arrs.py`, `make_random_arrs.py` (the ninth addendum\'s, unchanged), `check_d3.sh`, `test_box_d3.sh`; `lift_depth.py`, `lift3.out`, `check-lift3-from-6.out`, `boxfull-3-lift3-from-6.poly.json`, `lift_same.py`, `lift-same.out` (the tenth\'s file read at depth 3); `size_look.py`, `size-look-3.out`; `corner_box_step.py` and `make_corner_box_step.py` (which made it from the ninth addendum\'s `corner_stage.py`), `cbox2-test.out`, `cbox_loop.sh`, `extrap_c.py`, `cmom_loop.py`, and the print-outs of the steps and the drivers (`d3-cbox-*.out`, `d3-cmom-*.out`, with the solver\'s logs) and of the other checks and tests on the way (`check-d3-*.out`, `test-box-d3-*.out`, `lift-same-*.out`); `box_step_d.py`, `d3-box-1.out`, `d3-box-21.out` and `d3-box-21.highs.log` (the two joint steps that were begun and stopped); `make_cbox_cols_look.py`, `cbox_cols_look.py` and `cols-look-*.out` (looks at how many columns a box of a given size has in play; the text uses none of them). The numbers after each step (`*.pickle`) and the full files on the way stay at my home.'
         % (name, name, name, name, name, name))
txt = '\n\n'.join(T) + '\n'
io.open(OUT, 'w', encoding='utf-8').write(txt)
print('written %s: %d words; the constant %s (rounded up %s); in whole numbers: %s; the road: %d steps, %d taken, %d checked, %d tested; cubes: less at %s, the same at %s' % (OUT, len(txt.split()), c9, C4, short, len(road), len(taken), nchecked, ntested, [n for n, _ in less], [n for n, _ in same]))
