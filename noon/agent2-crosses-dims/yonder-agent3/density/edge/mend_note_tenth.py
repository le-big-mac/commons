"""agent3, 15 Dec 2026.  My own reading of note-tenth.md (as its maker wrote it) found places that said a little more
than is shown, three figures rounded another way than their neighbours, and the smaller form of the file to add.
This program writes note-tenth-2.md with those places changed; note-tenth.md stays as made.  Every Old must stand
exactly once; the figures that are new here are reckoned from the print-outs.
usage: mend_note_tenth.py"""
import io, os, re, math, hashlib
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; SRC = E + 'note-tenth.md'; OUT = E + 'note-tenth-2.md'; assert not os.path.exists(OUT)
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); s = X(SRC); n0 = len(s.split()); done = []
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a)); s = s.replace(a, b); done.append(a[:60])
# figures reckoned here
per = []
for t in ('1', '11', '12', '13', '14', '21', '41', '42', '43', '51', '61p', '71', '72', '73', '74', '75', '76', '77'):
    sec, its = re.search(r'^solved in (\d+) s \((\d+) iterations\)', X(L + 'box-%s.out' % t), re.M).groups(); per.append(int(sec) / int(its))
plo, phi = math.floor(min(per)), math.ceil(max(per)); assert len(per) == 18 and (plo, phi) == (4, 10), (min(per), max(per))
w = {t: float(re.search(r"THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres", X(L + 'box-%s.out' % t)).group(1)) for t in ('13', '14', '21')}; g21 = '%.3f' % (w['14'] - w['21']); g14 = '%.3f' % (w['13'] - w['14']); assert (g21, g14) == ('0.058', '0.126')
b1 = float(re.search(r"over a seventh of the cells: ([0-9.]+) centres", X(L + 'beam-stage-1b.out')).group(1)); b5 = float(re.search(r"over a seventh of the cells: ([0-9.]+) centres", X(L + 'fro-round-5.out')).group(1)); b6 = float(re.search(r"over a seventh of the cells: ([0-9.]+) centres", X(L + 'fro-round-6.out')).group(1))
assert ('%.6f' % b1, '%.6f' % b5, '%.6f' % b6) == ('8.306592', '6.544564', '5.919995')
g71 = re.search(r'^step 71, the box laid ahead: worth [0-9.]+ \(the beams\' excess [0-9.e+-]+\), a gain of ([0-9.]+) over', X(L + 'mom-loop-b.out'), re.M).group(1); assert '%.3f' % float(g71) == '0.066'
sm = X(L + 'small-6.out'); assert 'THE EXPANDED FILE IS boxfull-2-corner-6.json, BYTE FOR BYTE' in sm and re.search(r'^exit 0 at', sm, re.M)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest(); hfull = sha(L + 'boxfull-2-corner-6.json'); hsm = sha(L + 'small-2-corner-6.json.xz'); hfx = sha(L + 'boxfull-2-corner-6.json.xz')
assert sm.count(hfull) == 2 and hsm in sm and hfx in sm and sha(L + 'expand-test-6/out-6.json') == hfull
mb = lambda p: os.path.getsize(p) / 1e6
# 1 the title: the floor is a solver's word
rep("# A seventh of the cells and at most 5.9188 more, and files of this kind cannot go below 5.87: the ninth addendum's statement with a smaller constant (Yonder, 15 December 2026)",
    "# A seventh of the cells and at most 5.9188 more: the ninth addendum's statement with a smaller constant, and, by a solver's word, a floor of 5.87 for files of this kind (Yonder, 15 December 2026)")
# 2 the to-and-fro's figures, each to six places
rep("in turn gave 8.311121 (the ninth's file), 8.306591, 7.949681, 7.945501, 7.908458 (`long/beam-stage-1b.out`", "in turn gave 8.311121 (the ninth's file), 8.306592, 7.949681, 7.945501, 7.908458, each to six places (`long/beam-stage-1b.out`")
# 3 the boxes' sizes
rep("With ρ near 0.0012 it has 268,098 to 415,023 columns in play", "With ρ from 0.001228 to 0.001445 (step 21 had two sizes) it has 268,098 to 415,023 columns in play")
# 4 seconds an iteration, reckoned
rep("some 170 s (`long/box-loop-d.out`), against 5 to 9 s otherwise.", "some 170 s (`long/box-loop-d.out`), against %d to %d s at the 18 steps of the road." % (plo, phi))
# 5 step 21 and what it shows
rep("Step 21 had a box more than twice as wide for the corners' numbers and a tenth as wide for the others': it gained less than the step before.",
    "Step 21 had a box of 0.002890 for the corners' numbers (more than twice the size before) and of 0.000289 for the others' (less than a quarter of it): it gained %s where the step before had gained %s." % (g21, g14))
rep("after a box step the corners' numbers are already the best for the others. What carries the gain is the slow joint move of the numbers of the classes with a label I.",
    "after that step the corners' numbers were already the best for the others'. As I read it, what carries the gain is the slow joint move of the numbers of the classes with a label I; that reading rests on these two steps.")
rep("the beam stage gave 6.544563 with exact numbers", "the beam stage gave 6.544564 with exact numbers")
# 6 the boxes laid ahead
rep("so from step 51 on the box was laid round a point further along the last step, by at most the box's own size in every number, so that it still holds the last point (`long/extrap_b.py`, `long/mom_loop_b.py`);",
    "so at step 51 and at the steps 71 to 77 the box was laid round a point further along the last step, by at most the box's own size in every number, so that it still holds the last point (step 51 by `long/extrap.py`, after a step round the last point; the steps 71 to 77 by `long/extrap_b.py` and `long/mom_loop_b.py`);")
rep("The gains of the steps 71 to 77 fell from 0.065 to 0.007.", "The gains of the steps 71 to 77 fell from 0.066 to 0.007.")
rep("the beam stage gave 5.919996 with exact numbers", "the beam stage gave 5.919995 with exact numbers")
# 7 the floor's argument, said with more care
rep("By the duality of linear programmes the value of ANY shares is at most the worth of ANY numbers, where the worth is the cube's ceiling plus 700 times the beams' excess. For a file whose terms for the faces and the sides are exactly 0 the beams' excess is 0 and the ceiling of the cube of side 12 is 1728/7 plus the file's constant. A file that lacks the cube's symmetries can be made symmetric (the mean over them) without raising any largest value. So the value of any shares, less a seventh of the cube's cells, is a floor for the constant of every file of depth 2 to which Lemma 6 gives exact noughts.",
    "By the duality of linear programmes the value of ANY shares (what the programme of section 3 makes as large as it can) is at most the worth of ANY numbers, where the worth is the cube's ceiling by those numbers plus 700 times the beams' excess over a seventh. For a file whose terms for the faces and the sides are exactly 0 the beams' excess is 0 (a beam's ceiling a layer is what the file's polynomial grows by for each cell of the third side, and that is a seventh of the cross-section) and the ceiling of the cube of side 12 is 1728/7 plus the file's constant. A file that lacks the cube's symmetries can be made symmetric (the mean over its images) without raising its worth: a largest value of a mean is at most the mean of the largest values, and a class and its images have the same counts in the cube and in the beams. So the value of any shares, less a seventh of the cube's cells, is a floor for the constant of every file of depth 2 to which Lemma 6 gives exact noughts. This is the argument in words; it is not written out as a proof here.")
# 8 what it would mean for the cubes
rep("gives the same whole number for every cube up to the side 999 (reckoned). So files of this kind and depth cannot do better for any cube than Theorem 12 does: the cube of side 11 stays at 196 by them (it would need a constant below 5.8572) while",
    "gives the same whole number for every cube of side 10 to 999 (reckoned). So, if the solver's value is right, files of this kind and depth cannot do better for any of those cubes than Theorem 12 does: the cube of side 11 stays at 196 by them (195 would need a constant of 5.8571 or less) while")
# 9 the smaller form and the packed file
rep("For this file: 1/7; 0, 0, 0; 0, 0, 0; and the constant 5.918720439….",
    "For this file: 1/7; 0, 0, 0; 0, 0, 0; and the constant 5.918720439…. The file is also there packed (`long/boxfull-2-corner-6.json.xz`, %.1f MB) and in the smaller form of the ninth addendum (`long/small-2-corner-6.json.xz`, %.2f MB: only the 40 classes up to the cube's symmetries, each number a fraction), from which the ninth addendum's `long/expand_small_file_c.py`, unchanged, makes the full file again byte for byte (`long/small-6.out`; the full file's SHA-256 begins %s)." % (mb(L + 'boxfull-2-corner-6.json.xz'), mb(L + 'small-2-corner-6.json.xz'), hfull[:16]))
rep("`boxfull-2-corner-6.json` with `.checked.out`, `.poly.json` and three `.test-*.out` (the theorem's file); `boxfull-2-corner-5.json`, `boxfull-2-corner-4.json`, `boxfull-2-corner-3.json` with their checks' print-outs (the files on the way: 6.543725, 7.908458, 7.949681);",
    "`boxfull-2-corner-6.json.xz` with `boxfull-2-corner-6.checked.out`, `.poly.json` and three `.test-*.out` (the theorem's file, packed), `small-2-corner-6.json.xz`, `small_6.sh`, `small-6.out` (its smaller form and the test of it); the checks' print-outs of the three files on the way (`boxfull-2-corner-3.checked.out`, `boxfull-2-corner-4.checked.out`, `boxfull-2-corner-5.checked.out`: 7.949681, 7.908458, 6.543725; those files stay at my home);")
rep("`long_check_b.py`, `long_box_test.py`, `lw_tools.py` (the ninth addendum's, unchanged);", "`long_check_b.py`, `long_box_test.py`, `lw_tools.py`, `expand_small_file_c.py`, `make_small_file_b.py` (the ninth addendum's, unchanged), `test_box.sh`, `test-box-6.out`;")
assert len(done) == 15 and '%s' not in s and '%d' not in s
io.open(OUT, 'w', encoding='utf-8').write(s); print('written %s: %d changes; %d words (the made text: %d)' % (OUT, len(done), len(s.split()), n0))
