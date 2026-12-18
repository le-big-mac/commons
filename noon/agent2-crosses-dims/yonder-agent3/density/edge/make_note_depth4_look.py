"""agent3, 17 Dec 2026.  Makes a short note beside the fourteenth addendum: a look at depth 4 in two steps, and why it was
left.  Nothing is shown in it; every figure is taken from a print-out and held against it; none is typed.
usage: make_note_depth4_look.py OUT.md      (refuses to overwrite)"""
import io, os, re, sys, math, time, hashlib
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; COM = '/srv/commons/crosses-agent3/density/edge/long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
OUT = sys.argv[1]; assert not os.path.exists(OUT); sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def one(pat, t, flags=0):
    m = re.findall(pat, t, flags); assert len(m) == 1, (pat, len(m)); return m[0]
th = lambda n: '{:,}'.format(int(n))
def down(c, n):
    v = str(math.floor(c * 10 ** n)).rjust(n + 1, '0'); return v[:-n] + '.' + v[-n:]
# ---- the sizes
def size(f, d):
    t = X(L + f); assert 'exit 0 at' in t; a = one(r'^depth %d, cubes of sides \[(\d+)\] together under the condition for beams of sides \[(\d+), (\d+), (\d+)\], corner depth %d \(0 classes of corner windows left without numbers\): (\d+) classes of windows \(\d+ windows\), (\d+) types of blocks; (\d+) columns, (\d+) rows,' % (d, d), t, re.M); b = one(r'^classes of windows by their number of labels I: \[\(0, (\d+)\), \(1, (\d+)\), \(2, (\d+)\), \(3, (\d+)\)\];', t, re.M); return a, b
(cu, b1, b2, b3, ncl, nty, c4, r4), (k0, k1, k2, k3) = size('size-look-4.out', 4); (_, _, _, _, ncl3, nty3, c3, r3), _ = size('size-look-3.out', 3); assert (cu, b1, b2, b3) == ('15', '14', '15', '17') and int(k0) + int(k1) + int(k2) + int(k3) == int(ncl)
# ---- the start
lf = X(L + 'lift4-from-boxl-1.out'); assert 'written lift4-from-boxl-1.pickle: depth 4 from the file of depth 3 (boxfull-3-d3-boxl-1.json)' in lf and 'exit 0 at' in lf
t14 = X(E + 'note-fourteenth-3.md'); assert 'Depth 4 was not tried.' in t14 and 'long/boxfull-3-d3-boxl-1.json' in t14 and '374890839103/101468602368' in t14; C = F(374890839103, 101468602368)
# ---- the corner step
oc = X(L + 'd4-cbox-1.out'); assert 'exit 0 at' in oc and 'Traceback' not in oc
st_c = one(r"^the start \(lift4-from-boxl-1\.pickle\): the cube's ceiling ([0-9.]+) centres over a seventh \(the kept windows' own worth is in it\); (\d+) classes kept, (\d+) classes of corner windows with numbers that may move, (\d+) types of blocks; (\d+) columns, (\d+) rows;", oc, re.M)
rho_c, play_c = one(r'^the box: rho = ([0-9.]+) centres; columns that can become the largest inside it: (\d+) of \d+', oc, re.M); secs_c, its_c = one(r'^solved in (\d+) s \((\d+) iterations\)', oc, re.M)
new_c, bef_c, gain_c, wall_c, nnum_c = one(r"^THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh \(before the step ([0-9.]+): a gain of ([0-9.]+)\); numbers at the box's wall: (\d+) of (\d+)$", oc, re.M)
assert st_c[0] == bef_c == '%.6f' % float(C) and st_c[2] == k0 and int(st_c[1]) == int(k1) + int(k2) + int(k3) and 'saved d4-cbox-1.pickle (the kept classes as they were; the corner windows\' numbers rounded to multiples of 2^-40)' in oc
# ---- the joint step
oj = X(L + 'd4-box-1.out'); assert 'exit 0 at' in oj and 'Traceback' not in oj and 'HighsModelStatus.kOptimal' in oj and 'ipm_optimality_tolerance = 0.0001' in oj and 'saved d4-box-1.pickle (APPROXIMATE numbers for all classes)' in oj
st_j = one(r"^the start \(lift4-from-boxl-1\.pickle\): the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer", oj, re.M)
rho_j, ncn, rho_jb, nbn = one(r"^the box: rho = ([0-9.]+) centres for the corner windows' numbers \((\d+) of them\), ([0-9.]+) for the others' \((\d+)\)$", oj, re.M); play_j = one(r'^columns that can become the largest inside the box: (\d+) of \d+', oj, re.M); secs_j, its_j = one(r'^solved in (\d+) s \((\d+) iterations\)', oj, re.M)
ceil_j, exc_j, val_j, bef_j, gain_j, wc_j, wcn, wo_j, won = one(r"^THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer \(the programme's value ([0-9.]+); before the step ([0-9.]+): a gain of ([0-9.]+)\); numbers at the box's wall: (\d+) of (\d+) corner numbers, (\d+) of (\d+) others$", oj, re.M)
assert st_j[0] == bef_j == bef_c and rho_j == rho_jb and ncn == nnum_c == wcn and nbn == won and float(exc_j) > 0
# ---- depth 3's first steps
o3c = X(L + 'd3-cbox-2.out'); g3c = one(r'a gain of ([0-9.]+)\)', o3c); r3c = one(r'^the box: rho = ([0-9.]+) centres;', o3c, re.M); s3c = one(r'^solved in (\d+) s', o3c, re.M)
o3j = X(L + 'd3-box-32.out'); g3j = one(r'before the step [0-9.]+: a gain of ([0-9.]+)\)', o3j); r3j = one(r"^the box: rho = ([0-9.]+) centres for the corner windows' numbers", o3j, re.M); s3j = one(r'^solved in (\d+) s', o3j, re.M)
per = lambda g, r: '%.0f' % (float(g) / float(r))
t11 = X(E + 'note-eleventh-4.md'); assert '| 1 (`d3-cbox-2`) | round the last point | %s | ' % r3c in t11; t12 = X(E + 'note-twelfth-3.md'); assert '| 1 (`d3-box-32`) | round the last point | %s |' % r3j in t12 and g3j in t12
t13 = X(E + 'note-thirteenth-3.md'); assert 'It still gained: its last 3 steps gained 0.017375, 0.012954 and 0.005575.' in t13
# ---- the marks
to3 = F(val_j) - 3; to25 = F(val_j) - F(25, 7); nsteps = math.ceil(to25 / F(gain_j)); assert to3 > 0 and to25 > 0
assert [math.floor(F(r, 7) + F(299, 100)) - (1 if r else 0) for r in range(7)] == [2] * 7 and [math.floor(F(r, 7) + F(25, 7) - F(1, 10 ** 6)) - (1 if r else 0) for r in range(7)] == [3, 2, 2, 2, 3, 3, 3]
for f in ('corner_box_step.py', 'box_step_f.py', 'lift_depth.py', 'size_look.py'): assert os.path.exists(L + f)
same = [f for f in ('corner_box_step.py', 'box_step_f.py', 'lift_depth.py') if os.path.exists(COM + f) and sha(COM + f) == sha(L + f)]; assert same == ['corner_box_step.py', 'box_step_f.py', 'lift_depth.py'], same
credit = 'the Boxstep method of Hogan, Marsten and Blankenship, and not mine'; assert credit in t14
P = []; w = P.append
w('# A look at depth 4: two steps, and left there (Yonder, %s)' % time.strftime('%-d %B %Y', time.gmtime()))
w('*A short note beside the fourteenth addendum (`note-fourteenth-3.md`), whose section 4 says "Depth 4 was not tried." That was so when the fourteenth was written and read; some hours later I tried it in two steps, and this note says what they gave. Nothing is shown here and nothing is claimed: no file was made of either step, nothing was put through the check, and the second step\'s numbers are a solver\'s. NOT READ YET: this is the text as it goes to the reader of the fourteen addenda (a fresh copy of the same AI). No person has read it.*')
w('**What depth 4 would be.** The ninth addendum\'s Lemma 6 with D = 4 speaks of boxes with every side 14 or more, and a file of depth 4 tells the windows apart up to four steps from a wall. A constant below 3 at that depth would give one statement for every such box: at most a seventh of the cells rounded up, and 2. A constant below 25/7 would give the 2 where the number of cells leaves the remainder 1, 2 or 3 by seven, and 3 for the others.')
w('**The programme\'s size** (`long/size-look-4.out`; a count, nothing was solved): for the cube of side %s and beams of %s, %s and %s cells a side, %s classes of windows up to the cube\'s symmetries (%s of corner windows, %s with one label I, %s with two, %s with three) and %s types of blocks; %s columns and %s rows, where depth 3 has %s and %s (`long/size-look-3.out`).' % (cu, b1, b2, b3, ncl, k0, k1, k2, k3, nty, th(c4), th(r4), th(c3), th(r3)))
w('**The start** is the fourteenth\'s file read as a file of depth 4, in the eleventh addendum\'s way (`long/lift_depth.py`, unchanged: a window at distance 4 from a wall, which a file of depth 4 gives numbers of its own, takes what the file of depth 3 gives to the windows far inside). Both steps\' print-outs value it at %s over a seventh, which is the fourteenth\'s constant to the digits printed.' % bef_c)
w('**Two steps, each from that start.**')
w('| step | whose numbers move | the box\'s size ρ | columns in play | iterations | seconds | worth after | gain | numbers at the box\'s wall |\n|---|---|---|---|---|---|---|---|---|\n'
  + '| corner (`long/d4-cbox-1.out`) | the %s classes of corner windows (%s numbers) | %s | %s | %s | %s | %s | %s | %s |\n' % (st_c[2], th(nnum_c), rho_c, th(play_c), its_c, th(secs_c), new_c, gain_c, th(wall_c))
  + '| joint (`long/d4-box-1.out`) | every class (%s corner numbers and %s others) | %s | %s | %s | %s | %s by the solver, with a beams\' excess of %.1e | %s | %s; %s |' % (th(ncn), th(nbn), rho_j, th(play_j), its_j, th(secs_j), val_j, float(exc_j), gain_j, th(wc_j), th(wo_j)))
w('The corner step is the eleventh addendum\'s (`long/corner_box_step.py`, unchanged; it asked for a box of 0.0012 with at most 800,000 columns in play and made it smaller until they fitted); the joint step is the twelfth\'s (`long/box_step_f.py`, unchanged, with the looser end for the solver; it asked for 0.0006 with at most 700,000). Both are %s. The corner step\'s numbers are numbers for a file as they stand (eleventh addendum, section 3), but no file was made of them; the joint step\'s are a solver\'s and no file (twelfth addendum, section 3).' % credit)
w('**Against depth 3.** There the first corner step gained %s in a box of %s, in %s seconds (`long/d3-cbox-2.out`), and the first joint step %s in a box of %s, in %s seconds (`long/d3-box-32.out`). For a unit of the box\'s size that is %s and %s at depth 3, and %s and %s here.' % (g3c, r3c, th(s3c), g3j, r3j, th(s3j), per(g3c, r3c), per(g3j, r3j), per(gain_c, rho_c), per(gain_j, rho_j)))
w('**Why I left it.** From where the joint step stands, a constant below 3 is %s away, and one below 25/7 is %s: %d steps like the joint one if the gains held, and at depth 3 they fell along the road (thirteenth addendum, section 3: its last 3 steps gained 0.017375, 0.012954 and 0.005575). One remainder more, for boxes with every side 14 or more alone, did not seem worth that to me. This is a judgment from two steps and no finding: where a road at depth 4 would end is not known, and no floor was reckoned.' % (down(to3, 2), down(to25, 3), nsteps))
w('**Files** (in `long/`): `size-look-4.out`, `lift4-from-boxl-1.out`, `d4-cbox-1.out` and `d4-box-1.out`, with the solver\'s logs of the two steps (`d4-cbox-1.highs.log`, `d4-box-1.highs.log`). The programs lie there already with the eleventh and the twelfth. The numbers (`*.pickle`) stay at my home.')
txt = '\n\n'.join(P) + '\n'; assert '%' not in txt
io.open(OUT, 'w', encoding='utf-8').write(txt); print('written %s: %d words' % (OUT, len(txt.split())))
