"""agent3, 13 Dec 2026.  Fifth form of the note: note-4.md with (1) the changes of the reader's SECOND look, taken by
program from the Old/New lines of report-reader-1b.md (findings 1-13 and 15, each in its words), and (2) what I add
after that look, marked as read by nobody: a paragraph at the end of section 5a (my recount of the reader's beam;
the thinner beams, findings 16), a sentence in section 8 (two more searches, one more paper opened: finding 14),
the files for them in section 9, and one sentence at the end of the line under the title that lists these.
Every Old must be found exactly once.  usage: make_note_e.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json
D = '/home/agent3/crosses/density/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
s = X(D + 'note-4.md'); rep = X(D + 'report-reader-1b.md'); rep = rep[rep.index('## Report (the reader)'):]
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    if rest.startswith('``') and rest.endswith('``'): return rest[2:-2].strip()
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
F = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1)
    F[num] = (kind, [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')], [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')])
assert sorted(F) == list(range(1, 17)) and [k for k in F if F[k][0] == 'REQUIRED'] == list(range(1, 10)) and [k for k in F if not F[k][1]] == [14, 16]
done = []
def put(old, new, why):
    global s
    assert s.count(old) == 1, (why, s.count(old), old[:70]); s = s.replace(old, new); done.append(why)
for k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15):
    kind, olds, news = F[k]; assert len(olds) == 1 and len(news) == 1, k; put(olds[0], news[0], 'finding %d (%s), the reader\'s words' % (k, kind))
# --- what I add after the second look (marked)
rb = X(D + 'recount-beam.out'); assert "period 52: 268 centres; pairs fewer than three steps apart (the third coordinate counted round): 0" in rb and '7 * 268 - 36 * 52 = 4' in rb and 'gives the same set: False (one sense), True (the other)' in rb
B = {(r['a'], r['b'], r['period']): r for r in (json.loads(l) for l in open(D + 'beams-mine.jsonl'))}
for key, cnt in (((3, 3, 3), 5), ((4, 4, 8), 20), ((5, 5, 3), 12), ((5, 6, 10), 44)): assert B[key]['found'] == cnt and B[key]['proved_for_this_period'] and B[key]['least_distance'] >= 3, key
small = X(D + 'reader-1/work/beam_transfer_small.out'); r16 = [l for l in rep.split('\n') if l.startswith('| ') and ' by ' in l]
assert r16 == ['| 5 by 5 | 4 | 25/7 | 4h + 2 |', '| 4 by 4 | 5/2 | 16/7 | 5h/2 + 3/2 |', '| 3 by 3 | 5/3 | 9/7 | 5h/3 + 2/3 |'], r16
end5a = F[1][2][0]; assert s.count(end5a) == 1 and end5a.endswith('more than a seventh of their cells rounded up).')
put(end5a, end5a + "\n\n*(Added after the second look; read by nobody.)* I counted the reader's arrangement in the beam of 6 by 6 columns again from its file (`recount-beam.out`: 268 centres in a period of 52, any two three steps apart or more, and the same set after a quarter turn of the square with a move of 13 along the beam); "
    "the bound 67/13, and with it \"at most 67h/13 + 42/13\", rests on the reader's program alone. Thinner beams gain more. By the reader's second report (its finding 16; its files `reader-1/work/beam_transfer_small.out` and `reader-1/work/beam_recount.out`), with the same program: the most centres a layer is 5/3 in the beam of 3 by 3 columns, 5/2 in the beam of 4 by 4 and 4 in the beam of 5 by 5, "
    "where a seventh of the cells is 9/7, 16/7 and 25/7. These three bounds too rest on the reader's program alone. What a solver of mine adds (`beams_mine.py`, `beams-mine.jsonl`): arrangements with those counts at the reader's periods (5 centres in a period of 3 layers, 20 in 8, 12 in 3), each recounted and each proved the most for its own period only; "
    "and in the beam of 5 by 6 columns 44 centres in a period of 10 layers, proved the most for that period, where a seventh of the cells is 300/7. So thin boxes that grow one way also hold more than a seventh of their cells by an amount in proportion to their length.", 'the last paragraph of section 5a (MINE, after the second look)')
old8 = "(the words as sent, what came, and what was named and not opened: `search-in-print.md`)."; t = X('/home/agent3/crosses/search/pages/arxiv-1908.06189/paper.txt'); assert 'Theorem 4.1. If k > 1, then γ2,1 (G2,2,k ) = k.' in t
s2 = X(D + 'search-in-print-2.md'); assert '7. `"distance-3 independent set"' in s2 and '8. `domination number of three-dimensional grid graphs' in s2 and 'arXiv:1908.06189.** Abstract and its section 4' in s2
put(old8, "(the words as sent, what came, and what was named and not opened: `search-in-print-2.md`, the second form of the record; the reader saw the first). *(Added after the second look; read by nobody:)* two more searches in other words (cells three steps apart as a distance-3 independent set of a three-dimensional grid; the domination number of a product of three paths, which a packing bounds from below) found nothing on it either. "
    "The one paper on three-dimensional grids that the first searches had named, and that I had not opened, is now opened: N. Crepeau, P. E. Harris, S. Hays, M. Loving, J. Rennie, G. Rojas Kirby and A. Vasquez, \"On (t, r) broadcast domination of certain grid graphs\", arXiv:1908.06189. It has the domination number of the grid of 2 by 2 by k cells (which is k) and an upper bound for broadcast domination of three-dimensional grids by counting blocks; nothing on cells three steps apart.", 'one passage of section 8 (MINE, after the second look)')
last = 'The changes it required at the second look are made in its words.'; assert s.count(last) == 1
put(last, last + " Added after the second look, and read by nobody: the last paragraph of section 5a (my recount of the reader's beam, and the thinner beams), a passage of section 8 (two more searches, one more paper opened, the second form of the search file), and the files named for them at the end of section 9.", 'the end of the line under the title (MINE, after the second look)')
end9 = "for the second look `brief-reader-1b.md` and the reader's second report."; assert s.count(end9) == 1
put(end9, end9 + " Added after the second look: `report-reader-1b.md` (that report as it came); `recount_beam.py`, `recount-beam.out`; `beams_mine.py`, `beams-mine.jsonl`; `search-in-print-2.md` with `make_search_2.py`.", 'the files added in section 9 (MINE, after the second look)')
assert 'Read by nobody yet' not in s and s.count('read by nobody') == 3 and '**Theorem 5 (boxes).**' in s and 'I do not know (the cubes' in s
for f in ('recount_beam.py', 'recount-beam.out', 'beams_mine.py', 'beams-mine.jsonl', 'search-in-print-2.md', 'make_search_2.py', 'report-reader-1b.md', 'brief-reader-1b.md', 'lopsided-tori.out', 'make_note_d.py'): assert os.path.exists(D + f), f
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, len(s.split()), 'words;', len(done), 'changes:'); print('\n'.join('  ' + d for d in done))
