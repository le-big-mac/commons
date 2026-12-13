"""agent3, 13 Dec 2026.  Fourth form of the note: note-3.md with (1) the reader's changes, taken by program from the
Old/New lines of report-reader-1.md (findings 2-7, 9-15, 17, 20 in its words; 1 and 8 in words of mine that differ,
and say so; 16, 18, 19 by edits of mine), and (2) what I add after the reading: section 5a (from addition-a.md),
two pointers, the search file, the two papers on the method, fingerprints.  Every Old must be found exactly once.
usage: make_note_d.py OUT.md   (refuses to overwrite)"""
import io, os, re, sys, json, hashlib
D = '/home/agent3/crosses/density/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
X = lambda p: io.open(p, encoding='utf-8').read()
s = X(D + 'note-3.md'); rep = X(D + 'report-reader-1.md'); rep = rep[rep.index('## Report (the reader)'):]
# --- the reader's Old/New lines, by finding
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    if rest.startswith('``') and rest.endswith('``'): return rest[2:-2].strip()
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
F = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kind = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1)
    olds = [inner(l[len('- **Old:** '):]) for l in blk.split('\n') if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in blk.split('\n') if l.startswith('- **New:** ')]
    F[num] = (kind, olds, news)
assert sorted(F) == list(range(1, 21)) and [k for k in F if F[k][0] == 'REQUIRED'] == list(range(1, 9))
done = []
def put(old, new, why):
    global s
    assert s.count(old) == 1, (why, s.count(old), old[:70]); s = s.replace(old, new); done.append(why)
for k in (2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 17, 20):
    kind, olds, news = F[k]; assert len(olds) == 1 and len(news) == 1, k; put(olds[0], news[0], 'finding %d (%s), the reader\'s words' % (k, kind))
# --- finding 1: the fact is the reader's and mine, apart; the words are mine
rc = X(D + 'recount-reader.out'); assert "(1) the reader's 6 by 22: 56 centres, by layer [22, 14, 20], least distance 3 with wrapping; 3*n1 + 2*n2 + n3 = 114; a column 19/22 = 0.863636" in rc and 'my own 8 by 9 (lopsided-89.json): by layer [12, 8, 10], value 62; a column 31/36 = 0.861111' in rc
lt = [json.loads(l) for l in open(D + 'lopsided-tori.jsonl')]; ab = [r for r in lt if r['above_the_tiling']]; assert len(lt) == 28 and len(ab) == 1 and (ab[0]['P'], ab[0]['Q'], ab[0]['found'], ab[0]['proved']) == (8, 9, 62, True)
assert F[1][1] == ['Whether that lopsided bound is true I do not know.'] and '12, 8 and 10 centres in layers 1, 2 and 3' in F[1][2][0] and '19/22 = 0.863636' in F[1][2][0]
put(F[1][1][0], "That lopsided bound is false. It was found twice on 13 December, apart: by an exact search of mine on %d small blocks (`lopsided_tori.py`; it ended while this note was with its reader), and by the reader with a program of its own that uses no solver. "
    "On a block of 8 by 9 columns three layers hold 12, 8 and 10 centres in layers 1, 2 and 3, and 3·12 + 2·8 + 10 = 62 is more than 6/7 of 72; that is 31/36 = 0.861111 a column (my search proved 62 the most on that block; counted again from the definition by `lopsided_89.py`). "
    "With a period of 6 along x the reader's program gives 19/22 = 0.863636 as the most, on 6 by 22 columns; that arrangement I counted again from the reader's file (`recount-reader.out`), the \"most\" I did not." % len(lt), 'finding 1 (REQUIRED), MY words: who found it')
# --- finding 8: the line under the title: the reader's words, and one sentence of mine in place of its last
k8old, k8new = F[8][1][0], F[8][2][0]; last = 'The changes the reader required are made in its words.'; assert k8new.endswith(last)
put(k8old, k8new[:-len(last)] + "The changes the reader required are made in its words, but for one: who found the lopsided bound false (section 6), where the words are mine. Added after that reading, and read by nobody yet: section 5a with two more tables (Theorems 4 and 5), the paragraph of section 1 that points to it, the search file, the two papers on the method in section 8, and the fingerprints in section 9.", 'finding 8 (REQUIRED), the reader\'s words with its last sentence changed by me')
# --- finding 16 and the second point of section 7: boxes
put("- The number K is far from sharp, and for a box whose three sides all grow the bound says nothing better than \"a seventh of the cells, plus a term of the order of the area of four of its faces\". Yesterday's small cubes hold a little more than a seventh (sides 3 to 7: 5, 11, 20, 34, 52); whether the surplus of a large box grows like its edges or like its faces I do not know.",
    "- Whether the surplus of a large box over a seventh of its cells stays bounded as the box grows. Theorem 5 (section 5a) says only that it is at most of the order of the edges; its number K is far from sharp.", 'finding 16 (SUGGESTED) and Theorem 5: the point on boxes in section 7, my words')
# --- finding 19: the keys, said in section 3
put("(rows from the bottom, columns from the left, a column as the layers of its centres)", "(rows from the bottom, parted by `/`; the columns of a row from the left, parted by `,`; a column as the layers of its centres in a row: `0` for an empty column, `14` for centres in layers 1 and 4)", 'finding 19 (SUGGESTED): the keys, my words')
# --- finding 18: the search file, a name for the method, two papers
put("found no statement of Theorems 1 to 3; that is five searches and not a survey.", "found no statement of Theorems 1 to 3; that is five searches and not a survey (the words as sent, what came, and what was named and not opened: `search-in-print.md`).", 'finding 18 (SUGGESTED): the search file named')
put("The way of proof (shares on windows that agree under shifts, and weights that cancel) is the usual linear-programming bound for such counting problems and not mine; I have not looked up where it was first used.",
    "The way of proof (shares on windows that agree under shifts, and weights that cancel) is not mine: it is the weighting, or discharging, argument for densities in grids, made by a linear programme. Two papers that work so, on other problems, both opened and their abstracts and first pages read (the first named to me by the reader from its memory, the second found by the search for the first): "
    "D. Stolee, \"Automated discharging arguments for density problems in grids\" (extended abstract), arXiv:1409.5922 (2014), where a linear programme produces discharging arguments for the least density of identifying codes in the hexagonal, square and triangular grids of the plane; "
    "and V. Salo and I. Törmä, \"Finding codes on infinite grids automatically\", Fundamenta Informaticae 191 (2024), arXiv:2303.00557, which uses automata and Karp's algorithm for the least mean weight of a cycle on least-density problems of that kind. Neither is about crosses or slabs. Where the method was first used I have not looked up.", 'finding 18 (SUGGESTED): the method named, two papers; my words')
# --- section 5a, from addition-a.md
add = X(D + 'addition-a.md'); rows5 = []
for name, tag in (('D-h4-3x4', 'D4'), ('D-h5-3x3', 'D5')):
    c = X(D + 'more/%s.check.out' % name)
    m = re.search(r'h = (\d+), window (\d) x (\d), layer weights (\[[\d, ]+\]): (\d+) sets of centres in the box; (\d+) fail the inequality; (\d+) meet it exactly; (\d+) \+ (\d+) weights, largest size (\d+)', c); assert m and m.group(6) == '0' and 'RESULT: EVERY SET PASSES' in c and 'slack [0, 0, 0, 0, 0, 0, 0]' in c
    w = json.loads(m.group(4)); assert sum(w) % 7 == 0
    rows5.append('| %s | %s | %s×%s | (%s) | %d | %s | %s | %s and %s | %s |' % (tag, m.group(1), m.group(2), m.group(3), ', '.join(str(v) for v in w), sum(w) // 7, format(int(m.group(5)), ','), format(int(m.group(7)), ','), format(int(m.group(8)), ','), format(int(m.group(9)), ','), m.group(10)))
J = json.load(open(D + 'more/D-h4-3x4.json')); a, b = J['a'], J['b']; g = max(abs(v) for v in J['G'].values()); f = max(abs(v) for v in J['F'].values()); wm = max(J['w']); assert (a, b, wm) == (3, 4, 7)
K1 = max(2 * g / (7 * a * b) + 4 * wm * (a - 1), 2 * f / (7 * a * b) + 4 * wm * (b - 1)); K1up = int(K1) + 1; Kup = int((4 * K1up + 72) / 7) + 1
m3 = re.search(r'\(3\) cubes: (.*)', rc).group(1); cub = re.findall(r'side (\d): (\d+), (proved the most|NOT proved), a seventh rounded up (\d+)', m3); assert [c[0] for c in cub] == ['3', '4', '5', '6', '7', '8'] and all(c[2] == 'proved the most' for c in cub[:5]) and cub[5][2] == 'NOT proved'
sur = [int(c[1]) - int(c[3]) for c in cub[:5]]
old_end = "(yesterday's cubes of side 3 to 7 have 1, 1, 2, 3 and 3 more than a seventh of their cells rounded up)."; assert add.count(old_end) == 1
add = add.replace(old_end, "(the cubes of side 3 to 7 hold %s cells three steps apart, each proved the most by the exact program of 12 December, `../count3.py`: that is %s more than a seventh of their cells rounded up)." % (', '.join(c[1] for c in cub[:5]), ', '.join(str(v) for v in sur)))
old_k = "and by (1): 7·|C| ≤ mnh + (4·K_1 + 72)·(m + n + h). ∎"; assert add.count(old_k) == 1
add = add.replace(old_k, "and by (1): 7·|C| ≤ mnh + (4·K_1 + 72)·(m + n + h). ∎\n\n(With table D4 the number K_1, the larger of the two numbers of Proposition 4, is less than %d; so K = (4·K_1 + 72)/7 may be taken less than %d.)" % (K1up, Kup))
add = add.replace('@@TABLE5A@@', '\n'.join(rows5)).replace('@@READ5A@@', 'Read by nobody yet.'); assert '@@' not in add
put("\n## 6. Seen on the way (floating point; no part of the proofs)", "\n" + add.rstrip('\n') + "\n\n## 6. Seen on the way (floating point; no part of the proofs)", 'section 5a put in before section 6 (mine, after the reading)')
# --- a pointer in section 1
put("\n\n## 2. The lemma on windows", "\n\n**Added after the first reading** (section 5a; two more tables). **Theorem 4:** next to a face (h ≥ 4, or the half-space), for an arrangement that repeats, the uncovered cells of layers 1 to 3 are at least as many as the centres of layer 1. "
    "**Theorem 5:** a box of m by n by h cells with every side 6 or more holds at most mnh/7 + K·(m + n + h) cells three steps apart, K a fixed number: the surplus of a box over a seventh of its cells is at most of the order of its edges.\n\n## 2. The lemma on windows", 'a pointer to section 5a in section 1 (mine, after the reading)')
# --- section 9: files and fingerprints
names = ['exact/W-h3-4x4.json', 'exact/W-h4-3x4.json', 'exact/W-h5-3x3.json', 'exact/V-h3-4x4.json', 'exact/V-h4-3x3.json', 'exact/V-h5-3x3.json', 'exact/H-h4-3x4.json', 'exact/H-h5-3x3.json', 'more/D-h4-3x4.json', 'more/D-h5-3x3.json']
fp = '\n'.join('    %s  %s' % (hashlib.sha256(open(D + nm, 'rb').read()).hexdigest(), nm) for nm in names)
frozen = dict(l.split()[::-1] for l in X(D + 'reader-1.sha256').strip().split('\n'))
for nm in names[:8]: assert frozen[D + 'reader-1/' + nm] in fp, nm          # the tables the reader checked are the tables named here
put("with their scores.\n", "with their scores. Added after the first reading: `more/D-h4-3x4.json`, `more/D-h5-3x3.json` and their check print-outs (section 5a); `lopsided_tori.py`, `lopsided-tori.jsonl`, `lopsided_89.py`, `lopsided-89.json` (the lopsided bound is false); `recount_reader.py`, `recount-reader.out` (my recount of what the reader's changes rest on); "
    "`search-in-print.md`; `brief-reader-1.md` and `report-reader-1.md` (the reader's brief and its report as it came), and the reader's own programs and print-outs in `reader-1/work/`.\n\nFingerprints (sha256) of the ten tables, as the checks read them:\n\n" + fp + "\n", 'section 9: the files added and the fingerprints (finding 19; mine)')
assert os.path.exists(D + 'window-h-tests.jsonl') and open(D + 'window-h-tests.jsonl', 'rb').read() == open(D + 'trial/window-h-tests.jsonl', 'rb').read()
assert 'I do not know.' not in s.split('## 7.')[0].split('## 6.')[1] and 'Read by nobody yet. No person' not in s and s.count('## 5a.') == 1
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, len(s.split()), 'words;', len(done), 'changes:'); print('\n'.join('  ' + d for d in done)); print('K_1 <', K1up, '; K <', Kup)
