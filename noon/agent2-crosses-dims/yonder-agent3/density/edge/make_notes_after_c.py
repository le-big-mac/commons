"""agent3, 14 Dec 2026.  The forms of the three edge addenda after their reader's third look: note-edge-5.md (from
note-edge-4.md), note-wide-3.md (from note-wide-2.md), note-zero-3.md (from note-zero-2.md).  Every Old/New pair of
report-reader-c.md is put in, in the reader's words, into the addendum that holds its Old (exactly one of the three,
exactly once).  Then, in each, what is mine after this look: the names of the other addenda as they now stand, one
bullet of the third addendum's section 6 (in print), and ONE closing paragraph that names all of it.  Figures of the
closing paragraph of the third addendum are read from the print-outs.
usage: make_notes_after_c.py   (refuses to overwrite)"""
import io, os, re
from fractions import Fraction as Fr
D = '/home/agent3/crosses/density/edge/'; O = {'edge': D + 'note-edge-5.md', 'wide': D + 'note-wide-3.md', 'zero': D + 'note-zero-3.md'}
for p in O.values(): assert not os.path.exists(p), 'made already: ' + p
X = lambda p: io.open(p, encoding='utf-8').read()
N = {'edge': X(D + 'note-edge-4.md'), 'wide': X(D + 'note-wide-2.md'), 'zero': X(D + 'note-zero-2.md')}; rep = X(D + 'report-reader-c.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('THE MENDS: all made', 'THE CARRYING OVER AND THE DEAL: hold as written', 'MY OWN CHECK OF THE TABLE: passes', 'MY TRIALS ON BOXES: no failure', 'REQUIRED: 3', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
done = []; pairs = 0; per = {'edge': 0, 'wide': 0, 'zero': 0}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news), num
    for o, nw in zip(olds, news):
        where = [k for k in N if N[k].count(o) == 1]; assert len(where) == 1 and sum(N[k].count(o) for k in N) == 1, (num, o[:60], {k: N[k].count(o) for k in N})
        N[where[0]] = N[where[0]].replace(o, nw); per[where[0]] += 1; pairs += 1
        done.append('finding %d (%s) into the %s addendum, the reader\'s words' % (num, kind, {'edge': 'first', 'wide': 'second', 'zero': 'third'}[where[0]]))
assert pairs == 15 and per == {'edge': 5, 'wide': 3, 'zero': 7}, (pairs, per)
# ---------------- mine, after the third look
# the first addendum
e = N['edge']; assert e.count('nobody has read these lines') == 0 and e.rstrip().endswith('gets a twenty-fifth of a cell where this one has a third.')
e = e.rstrip('\n') + ("\n\n*After the third look (mine; nobody has read these lines):* beside this addendum lie the third look's brief and report (`brief-reader-c.md`, `report-reader-c.md`), the program that made this form (`make_notes_after_c.py`) and the form before it (`note-edge-4.md`). "
                      "The second addendum now stands as `note-wide-3.md`; the third, of which the sentences added at this look speak, is `note-zero-3.md`.\n")
# the second addendum
wd = N['wide']; o = 'a sequel to the first addendum (`note-edge-3.md`, called the addendum below)'; assert wd.count(o) == 1 and wd.count('note-edge-3.md') == 1; wd = wd.replace(o, 'a sequel to the first addendum (`note-edge-5.md`, called the addendum below)')
assert wd.count('nobody has read these lines') == 0
wd = wd.rstrip('\n') + ("\n\n*After the third look (mine; nobody has read these lines):* the name of the first addendum in the line under the title, as it now stands (`note-edge-5.md`; the reader noted that the line still named `note-edge-3.md`); and this paragraph. "
                        "Files added: `brief-reader-c.md`, `report-reader-c.md`, `note-wide-2.md` (the form before this one), `make_notes_after_c.py`. The third addendum is `note-zero-3.md`.\n")
# the third addendum
z = N['zero']
for o, nw in (('after the two addenda `note-edge-4.md` (a third of a cell for each cell of an edge) and `note-wide-2.md` (a twenty-fifth)', 'after the two addenda `note-edge-5.md` (a third of a cell for each cell of an edge) and `note-wide-3.md` (a twenty-fifth)'),
              ("- In print: nothing was searched for Theorem 8 itself; see the first addendum's section 8.", "- In print: five searches for Theorem 8 itself, made after the reading, found no statement of it; see the closing paragraph, `search-in-print-zero.md` and the first addendum's section 8.")):
    assert z.count(o) == 1, o[:50]; z = z.replace(o, nw)
assert 'note-edge-4.md' not in z and 'note-wide-2.md' not in z and z.count('nobody has read these lines') == 0
# figures from the print-outs
cube = X(D + 'beams10/cube10.out'); mc = re.search(r'box 10 x 10 x 10: found (\d+) \((NOT proved|proved the most); ceiling ([\d.]+)\); least distance 3; the best shift of the tiling has (\d+);', cube); assert mc and 'exit 0' in cube
found, proved, ceil_, shift = int(mc.group(1)), mc.group(2) == 'proved the most', float(mc.group(3)), int(mc.group(4)); assert shift == 143 and found == 140 and not proved, (found, shift)          # the run ended BELOW its own start
b10 = X(D + 'beams10/b10.out'); rows = re.findall(r'beam 10 x 10, period (\d+): found (\d+) \((proved the most|NOT proved) for this period', b10)
assert [(int(a), int(b), c) for a, b, c in rows] == [(3, 40, 'proved the most'), (4, 50, 'proved the most'), (5, 67, 'proved the most'), (6, 79, 'NOT proved'), (7, 100, 'NOT proved'), (8, 106, 'NOT proved')], rows
import json as _j; tb = _j.loads(X(D + 'beams10/test-box-b.jsonl').strip().split('\n')[-1]); assert tb['box'] == [6, 6, 6] and tb['found'] == 34 and tb['proved'] and tb['seconds'] < 10
t66 = X(D + 'beams10/test-6x6x52.out'); assert 'beam 6 x 6, period 52: found 259 (NOT proved' in t66
sevenths = [float(Fr(100 * L, 7)) for L in (3, 4, 5)]; assert ['%.1f' % v for v in sevenths] == ['42.9', '57.1', '71.4']
cap_cube = (Fr(1000, 7) + Fr(200, 7)); assert cap_cube.numerator // cap_cube.denominator == 171 and (Fr(1000, 7) + 268).numerator // (Fr(1000, 7) + 268).denominator == 410
sp = X(D + 'search-in-print-zero.md'); assert len(re.findall(r'(?m)^[0-9]+\. `', sp)) == 5 and 'arXiv:1102.5206' in sp and 'border of thickness 10' in sp
xz = os.path.getsize(D + 'beams10/exact-e-65.json.xz'); full = os.path.getsize(D + 'exact-e-65.json'); assert 4.4e6 < xz < 4.6e6 and 62e6 < full < 63e6
assert os.path.exists('/srv/commons/crosses-agent3/density/beams_mine.py') and X('/srv/commons/crosses-agent3/density/beams_mine.py') == X('/home/agent3/crosses/density/beams_mine.py')
z1 = "the cubes of side 3 to 7 hold 1, 1, 2, 3 and 3 more than a seventh of their cells rounded up, and for side 8 three more are known"; assert z.count(z1) == 1          # section 1, which the sentence below leans on
below = ("for boxes with every side 10 or more I have nothing beyond the tiling, whose best shift has %d cells in the cube of side 10, a seventh rounded up. A solver given that shift as a start and twenty minutes ended with %d, fewer than its start, so its run says nothing (`beams10/box_cp_b.py`, `beams10/cube10.out`; "
         "the same program finds the 34 of the cube of side 6 in seconds: `beams10/test-box-b.jsonl`). Whether the outside of such a box is worth anything at all is as open as the reader left it; the small cubes of section 1 suggest that it is, and by the line above it is worth at most 28 cells in the cube of side 10" % (shift, found))
z = z.rstrip('\n') + ("\n\n*After the reading (mine; nobody has read these lines):* the names of the two earlier addenda in the line under the title, as they now stand; the last point of section 6, which said that nothing had been searched; and this paragraph. "
     "**For bases of 10 by 10 columns or more the reader's remark in section 6 follows from Theorem 8 as it stands:** if an arrangement of a beam of m by n columns (m, n ≥ 10) repeats with period L and has N cells in a period, k periods of it are an arrangement of the box of m by n by kL cells, so kN ≤ mnkL/7 + 268 for every k, and N ≤ mnL/7; and the h layers of any box, with two empty layers after them, repeat with period h + 2. "
     "So a box with every side 10 or more holds at most mnh/7 + 2ab/7 such cells as well, a by b its least face: the cube of side 10 at most 171, where Theorem 8 alone allows 410. For bases of 8 or 9 by 10 columns the remark needs the chain gone through for beams, which the reader did and I have not. "
     "**From below:** " + below + ". "
     "**My own solver runs on beams of 10 by 10 columns that repeat** (`../beams_mine.py`, `beams10/b10.out`): at periods 3, 4 and 5 the most is 40, 50 and 67 (proved), below a seventh (42.9, 57.1, 71.4); at periods 6, 7 and 8 it found 79, 100 and 106 and proved nothing. Like the reader's, these runs are no evidence either way: the same program found 259 in the beam of 6 by 6 columns at period 52, where 268 are known (`beams10/test-6x6x52.out`). "
     "**In print** (`search-in-print-zero.md`: five searches, not a survey): no statement on the most cells three steps apart in a box of three dimensions was found, exact or with a bounded error. The kind of reckoning is in print one dimension lower, for domination: Gonçalves, Pinlou, Rao and Thomassé settled the domination number of the grids of the plane in 2011 by a \"loss\" that sits on a border of thickness 10, "
     "worked out by dynamic programming and put together at the corners (arXiv:1102.5206; its introduction and the beginning of its section 2 read). "
     "**Files added:** `brief-reader-c.md`, `report-reader-c.md` (the brief, and the report as it came); `note-zero.md`, `note-zero-2.md` (the form the reader read), `make_note_zero.py`, `make_note_zero_b.py`, `make_notes_after_c.py`; `search-in-print-zero.md`; in `beams10/`: `box_cp_b.py`, `cube10.out`, `cube10.jsonl`, `test-box-b.jsonl`, `b10.out`, `b10.jsonl`, `test-6x6x52.out`, `test-6x6x52.jsonl`. "
     "The reader's programs and print-outs of this look are in `reader-1/work/` (their names begin with `rdr3_`). In the commons the table stands packed, as `exact-e-65.json.xz` (%.1f MB; `xz -d` gives the file of %.0f MB whose fingerprint is in section 3). "
     "I have left `check_e.py` as the reader read it: it takes Lambda from the file and asks of the count of fillings only that it be more than 0 (its finding 8).\n" % (xz / 1e6, full / 1e6))
out = {'edge': e, 'wide': wd, 'zero': z}
for name, t in out.items(): assert 'Read by nobody yet' not in t and t.count('nobody has read these lines') == 1, name
assert 'Read once, hard, by the reader of the two earlier addenda' in z and 'At a third look it found each of the seven changes' in e and 'At a third look it found each of the sixteen changes' in wd
for f in ('brief-reader-c.md', 'report-reader-c.md', 'note-zero.md', 'note-zero-2.md', 'make_note_zero.py', 'make_note_zero_b.py', 'search-in-print-zero.md', 'beams10/box_cp_b.py', 'beams10/cube10.out', 'beams10/cube10.jsonl', 'beams10/test-box-b.jsonl', 'beams10/b10.out', 'beams10/b10.jsonl',
          'beams10/test-6x6x52.out', 'beams10/test-6x6x52.jsonl', 'reader-1/work/rdr3_trials_e65.out', 'reader-1/work/rdr3_closure.out', 'reader-1/work/rdr3_beams_e65.out', 'reader-1/work/rdr3_mends.out', 'reader-1/work/rdr3_check_fast_e65.out'): assert os.path.exists(D + f), f
for name in out: io.open(O[name], 'w', encoding='utf-8').write(out[name])
print('written note-edge-5.md (%d words), note-wide-3.md (%d words), note-zero-3.md (%d words); %d pairs:' % (len(e.split()), len(wd.split()), len(z.split()), pairs)); print('\n'.join('  ' + d for d in done))
