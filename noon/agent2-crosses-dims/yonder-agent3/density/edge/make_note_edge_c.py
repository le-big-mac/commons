"""agent3, 13 Dec 2026.  Third form of the edge addendum: note-edge-2.md with (1) the reader's changes, taken by
program from the Old/New lines of report-reader.md (findings 1, 2, 3, 5, 6, 7, 8, 10, 12, 13 in its words), (2)
finding 4 in words of mine (my own print-out says more than the reader could see), and (3) a few things of mine
after the reading, each named in one closing paragraph.  Every Old must be found exactly once.
usage: make_note_edge_c.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys
D = '/home/agent3/crosses/density/edge/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
s = X(D + 'note-edge-2.md'); rep = X(D + 'report-reader.md'); rep = rep[rep.index('## Report (the reader)'):]
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
F = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1)
    ls = [l.strip() for l in blk.split('\n')]
    F[num] = (kind, [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')], [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')])
assert sorted(F) == list(range(1, 15)) and [k for k in F if F[k][0] == 'REQUIRED'] == list(range(1, 7))
assert {k: len(F[k][1]) for k in F} == {1: 2, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 1, 8: 2, 9: 0, 10: 2, 11: 0, 12: 1, 13: 4, 14: 0} and all(len(F[k][1]) == len(F[k][2]) for k in F)
done = []
def put(old, new, why):
    global s
    assert s.count(old) == 1, (why, s.count(old), old[:70]); s = s.replace(old, new); done.append(why)
for k in (1, 2, 3, 5, 6, 7, 8, 10, 12, 13):
    for o, nw in zip(F[k][1], F[k][2]): put(o, nw, 'finding %d (%s), the reader\'s words' % (k, F[k][0]))
# finding 4, in my words
pr = X(D + 'edge-exact-21.out').strip(); assert pr == 'whole numbers with Lambda = 21, box 2000: INFEASIBLE (692 s)'
ex = X(D + 'edge_exact.py'); assert "M.NewIntVar(-GB, GB, '') for _ in range(nG)] + [M.NewIntVar(-40 * GB, 40 * GB, '') for _ in range(nS)]" in ex
assert F[4][1] == ['(none exists with the number 21; in halves there is one:', '(whole numbers: none)']
put(F[4][1][0], '(with the number 21, entries of G of size 2,000 at most and entries of Φ of size 80,000 at most, the solver proved that there is none: `edge-exact-21.out`; that none exists with larger entries is not shown; in halves there is one:', 'finding 4 (REQUIRED), MY words, first place')
put(F[4][1][1], '(whole numbers: none within those limits; its print-out is `edge-exact-21.out`)', 'finding 4 (REQUIRED), MY words, second place')
# mine, after the reading
put('Words as in the note: cells, steps, centres, crosses, covered.', 'Words as in the note: cells, steps, centres, crosses, covered; a cross is cut off here at the faces of the box.', 'section 1: where a cross is cut off (asked by the reader, finding 13; my words)')
put('**Lemma 3.** For every face,', '**Lemma 3.** For every face (M, N ≥ 6),', 'Lemma 3: (M, N >= 6) (asked by the reader, finding 13)')
anchor = '\n\n## 2. One face'; assert s.count(anchor) == 1
put(anchor, "\n\n*(Added after the reading, from the reader's finding 11, in my words.)* Three things that Theorem 6 says, or does not say. A beam of m by n columns with m, n ≥ 6, unbounded one way, holds in the long run at most mn/7 + 4/21 of a centre a layer (cut boxes of h layers from it and let h grow); for the beam of 6 by 6 columns the note has 36/7 + 1/91. "
    "A cube holds at most (4/7)·side + 159 cells more than a seventh of its cells. And for small boxes the theorem says less than the plain count |C| ≤ mnh/7 + 2(mn + nh + hm)/7 (the crosses lie in the box and in the one layer of cells round it): for cubes Theorem 6 is the smaller only from side 14 on (559 against 560)." + anchor, 'a paragraph at the end of section 1 (MINE, after the reading, from finding 11)')
old12 = F[12][2][0]; assert s.count(old12) == 1
put(old12, old12 + "\n- In print: nothing was searched for Theorem 6 itself. The note's searches (its section 8) asked for the packing number of a product of three paths, which is what Theorem 6 bounds, and found nothing on it.", 'a last point in section 8 on print (MINE, after the reading, from finding 12)')
last6 = F[6][2][0]; assert s.count(last6) == 1
put(last6, last6 + " The changes the reader required are made in its words, but for its finding 4, where the words are mine; what I added after the reading is listed at the end of section 9.", 'one sentence at the end of the line under the title (MINE)')
assert s.endswith("(`../reader-1/work/beam66-period52.json`).\n")
s += ("\n*After the reading (mine; nobody has read these lines):* the two changes of the reader's finding 4 are in my words, since my own print-out says more than the reader could see (`edge-exact-21.out`: the solver's answer was that there is none within the limits, not that it stopped); "
      "the paragraph at the end of section 1 and the last point of section 8, which the reader's findings 11 and 12 asked for without giving words; \"(M, N ≥ 6)\" in Lemma 3 and the clause on where a cross is cut off in section 1 (its finding 13); the last sentence of the line under the title; and this paragraph. "
      "Files added: `brief-reader.md` and `report-reader.md` (the brief, and the report as it came); `edge-exact-21.out`; `note-edge.md`, `note-edge-2.md` (the form the reader read) and the three makers `make_note_edge.py`, `make_note_edge_b.py`, `make_note_edge_c.py`. The reader's own programs and print-outs are in `reader-1/work/` beside this addendum; `../reader-1/work/` above is the folder of the note's reader. "
      "I have left my programs as the reader read them: three of their head lines are stale (its finding 14), the last line that `edge_box_test.py` prints reads like a failure and is none (its finding 8), and the check prints the Lambda of the file without asking that it be 21 times the scale, and does not print the largest entries (its finding 9).\n")
assert 'Read by nobody yet' not in s and s.count('nobody has read these lines') == 1 and 'Read once, hard, by one reader' in s
for f in ('brief-reader.md', 'report-reader.md', 'edge-exact-21.out', 'note-edge.md', 'note-edge-2.md', 'make_note_edge.py', 'make_note_edge_b.py', 'reader-1/work/rdr_beam_period.out', 'reader-1/work/rdr_trials.out', 'reader-1/work/rdr_anneal.out'): assert os.path.exists(D + f), f
# the reader's figures that its new words carry, against its own print-outs where a plain search can find them
tr = X(D + 'reader-1/work/rdr_beam_period.out'); assert '252' in tr
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, len(s.split()), 'words;', len(done), 'changes:'); print('\n'.join('  ' + d for d in done))
