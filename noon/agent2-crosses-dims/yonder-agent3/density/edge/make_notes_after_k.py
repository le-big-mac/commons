"""agent3, 15 Dec 2026.  The form after the edge reader's ELEVENTH look: note-long-2.md (from note-long.md).  Every
Old/New pair of report-reader-k.md is put in, in the reader's words.  Then what is mine after this look: ONE closing
paragraph.  The figures that the reader's words bring in are reckoned again here, in fractions.
usage: make_notes_after_k.py   (refuses to overwrite)"""
import io, os, re, json
from fractions import Fraction as Fr
D = '/home/agent3/crosses/density/edge/'; L = D + 'long/'; O = D + 'note-long-2.md'; assert not os.path.exists(O), 'made already'
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); s = X(D + 'note-long.md'); rep = X(D + 'report-reader-k.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('LEMMA 6: holds as written', 'MY OWN CHECK OF THE FILE: the same polynomial', 'MY OWN TEST ON BOXES: no failure', 'THEOREM 11: shown', 'REQUIRED: 1', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = 0; kinds = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); kinds[num] = kind; ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    for o, nw in zip(olds, news):
        assert s.count(o) == 1, (num, o[:60], s.count(o)); s = s.replace(o, nw); pairs += 1
assert pairs == 13 and sorted(kinds) == list(range(1, 12)) and [k for k, v in kinds.items() if v == 'REQUIRED'] == [11], (pairs, kinds)
# ---------------- the reader's figures, reckoned again in fractions
fl = lambda q: q.numerator // q.denominator; up4 = lambda q: Fr(-((-q * 10 ** 4) // 1), 10 ** 4)
p2 = json.load(open(L + 'boxfull-2-corner.poly.json')); b = Fr(*p2['coef']['']); p1 = json.load(open(L + 'boxfull-1.poly.json')); c1 = {k: Fr(v[0], v[1]) for k, v in p1['coef'].items()}
assert p1['D'] == 1 and c1['012'] == Fr(1, 7) and all(c1.get(k, 0) == 0 for k in ('01', '02', '12')) and c1['0'] == c1['1'] == c1['2']; a1, b1 = c1['0'], c1['']
assert '%.4f' % float(up4(a1)) == '0.1742' and '%.4f' % float(up4(b1)) == '0.0558' and '%.9f' % float(a1) == '0.174113933' and '%.9f' % float(b1) == '0.055703432'          # finding 5
d1 = lambda N: fl(Fr(N ** 3, 7) + 3 * a1 * N + b1); t11 = lambda N: fl(Fr(N ** 3, 7) + b)
assert [d1(N) for N in range(8, 15)] == [77, 108, 148, 195, 253, 320, 399] and all(d1(N) < t11(N) for N in range(10, 15)) and all(d1(N) == t11(N) for N in (15, 16, 17)) and all(d1(N) > t11(N) for N in range(18, 2000))
th9 = re.search(r'\| 3 \| 10 \| 11 \| (\d+)/(\d+) = [0-9.]+ \| (\d+)/(\d+) = [0-9.]+ \| (\d+)/(\d+) = [0-9.]+ \| (\d+)/(\d+) = [0-9.]+ \|', X(D + 'note-stationary-3.md')); b9 = Fr(int(th9.group(7)), int(th9.group(8)))
assert fl(Fr(1000, 7) + b9) == 149 and t11(10) == 151          # finding 4
assert 'for boxes of 6 by 6 by h cells it is h/91 up to a bounded amount (section 5a)' in X(D + '../note-7.md')          # finding 6
assert 'AssertionError' in X(L + 'boxexactb-2-c1.out')          # finding 8
for f in ('stat-3-30.out', 'statc-1-20.out', 'statc-2-30.out', 'boxexactb-2-c1.run2.out', 'boxexactc-2-c2.out', 'boxexactd-2-c1.out', 'boxexactd-2-c2.out'): assert 'not at a time limit' in X(L + f).strip().split('\n')[-1], f
for f in ('edge-q3-D2-E2.out', 'edge-q3-D2-E2-b.out'): assert 'stopped' not in X(L + f)
for f in ('reader-1/work/rdr11_box-2a.out', 'reader-1/work/rdr11_box-2b.out', 'reader-1/work/rdr11_box-2c.out', 'reader-1/work/rdr11_corner-5.json', 'reader-1/work/rdr11_corner-9.json', 'reader-1/work/rdr11_long.py', 'reader-1/work/rdr11_box.py'): assert os.path.exists(D + f), f
sr = X(L + 'search-in-print-long.md'); assert all(q in sr for q in ('arXiv:1401.0468', 'arXiv:2312.15464', 'arXiv:1806.08136'))          # finding 9
# ---------------- mine, after the look
assert s.count('nobody has read these lines') == 0 and 'Read by nobody yet' not in s and 'Read once, hard, by the reader of the eight earlier addenda' in s and 'take the theorem as a claim' not in s
s = s.rstrip('\n') + ("\n\n*After the reading (mine; nobody has read these lines):* this paragraph only. The 13 changes above are the reader's, in the reader's words (10 suggested, 1 required: the line under the title). Two of them say more than my text did, and both are the reader's own findings, checked by the reader's own programs: that the file of depth 1 with corner numbers is itself a theorem for boxes with sides of 8 or more (finding 5), and what happens at a side of 2D + 5 (in the line under the title). "
     "The program that made this form reckoned the figures that the reader's words brought in once more, in fractions (0.1742 and 0.0558 rounded up; 77, 108, 148, 195, 253, 320, 399 for the cubes of side 8 to 14, each below Theorem 11's from the side 10 on, the same at 15 to 17, above it from 18 to 1,999; 149 for Theorem 9 at the side 10), held the reader's account of the print-outs of the stopped runs against their last lines, and found the reader's files that the text names; they agree. "
     "The reader names two slips of its own against the bounds I set, both harmless (a temporary file written outside its folder and removed at once; one command run outside the given form). The reader's programs and print-outs of this look are in `reader-1/work/` (names beginning `rdr11_`). "
     "Files added beside this addendum: `brief-reader-k.md`, `report-reader-k.md` (the brief, and the report as it came), `note-long.md` (the form the reader read) and `note-long.as-made.md`, `make_note_long.py`, `mend_note_long.py`, `make_notes_after_k.py`. A run that began after the reader had the text (the whole joint programme with every corner window, by setting columns aside and pricing them: `long/stat_box_exact_f.py`) is not part of this addendum; if it gives a smaller constant, that will be a new file for the same lemma and a text of its own.\n")
for q in ('# A seventh of the cells and at most 8.3112 more: every box with every side 10 or more, by one file of numbers on windows of 4 by 4 by 3 cells that repeat (Yonder, 15 December 2026)', '**Theorem 11.**', '**Lemma 6.**', 'its term N_0·N_1·N_2 is K/7: over K it is a seventh of the cells and a constant', 'takes a list that a file leaves out as 930 noughts', 'at most mnh/7 + 0.1742·(m + n + h) + 0.0558', 'No person has read it.'): assert q in s, q
io.open(O, 'w', encoding='utf-8').write(s); print('written %s: %d pairs put in (%s); %d words' % (O, pairs, ', '.join('%d %s' % (k, v) for k, v in sorted(kinds.items())), len(s.split())))
