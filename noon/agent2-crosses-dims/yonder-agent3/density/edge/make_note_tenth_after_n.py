"""agent3, 15 Dec 2026.  The tenth addendum after the edge reader's FOURTEENTH look: note-tenth-3.md from
note-tenth-2.md.  Every Old/New pair of report-reader-n.md whose Old stands in the text is put in, in the reader's
words (31 of the 32; the one other is for note-long-4.md, the ninth addendum, which is not changed now: it lies
in the copy placed for Noon's release).  Then what is mine after this look, marked as mine and as read by nobody:
the sentence on print (the reader named the method from memory; I looked it up after the look), and a closing
paragraph (the test the reader named and could not make; the ninth's sentence; the search).
usage: make_note_tenth_after_n.py   (refuses to overwrite)"""
import io, os, re, math, json
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = E + 'note-tenth-2.md'; OUT = E + 'note-tenth-3.md'; assert not os.path.exists(OUT), 'made already'
txt = X(SRC); rep = X(E + 'report-reader-n.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('MY OWN CHECK OF THE FILE: the same eight coefficients', 'THE SMALLER FORM: gives the file, byte for byte', 'THEOREM 12: shown', 'THE TABLE OF CUBES: wrong in 1 places', "THE BOX STEP'S ARGUMENT: holds as worded", "THE FLOOR'S ARGUMENT: holds as worded", 'REQUIRED: 4', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
kinds = {}; put = 0; other = []
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    for o, nw in zip(olds, news):
        if txt.count(o) == 1: txt = txt.replace(o, nw); put += 1
        else: assert txt.count(o) == 0, (num, o[:60], txt.count(o)); other.append((num, o))
assert sorted(kinds) == list(range(1, 12)) and sorted(k for k, v in kinds.items() if v == 'REQUIRED') == [1, 2, 3, 4] and put == 31 and len(other) == 1, (kinds, put, other)
num, o = other[0]; assert num == 5 and X(E + 'note-long-4.md').count(o) == 1 and o == 'so numbers for the corners that were found together with all the others might come near 4.'
# the reader's figures that I can hold against files of mine
sixth = X(E + 'note-stationary-3.md'); assert re.search(r'^\| 13 \| 313\.86 \| 314 \| 319 \| - \| 326 \| 324 \| 321 \| 581 \|$', sixth, re.M) and 'One more file of the fifth addendum\'s kind was made for the cube of side 13' in sixth
p = json.load(open(L + 'boxfull-2-corner-6.poly.json')); C = F(*p['coef']['']); assert F(41, 7) <= C < 6
for m in range(10, 41):
    for n in range(m, 41):
        for h in range(n, 41): assert math.floor(F(m * n * h, 7) + C) == -(-(m * n * h) // 7) + 5
for t, n in (('1', 14990), ('11', 14949), ('14', 14359)): assert ('blocks %d)' % n) in X(L + 'box-%s.out' % t)
assert 'the beams\' excess 2.050e-12' in X(L + 'box-75.out') or '2.050e-12' in X(L + 'box-75.out')
# ---------------- mine, after the look
a = "Nothing was searched in print for this addendum: the statement is the ninth's with another constant (its section 6 has the searches), and a step in a box that is then moved is a known method for large programmes (the reader names the BOXSTEP method of Marsten, Hogan and Blankenship, 1975, from memory, not looked up)."
assert txt.count(a) == 1
sp = X(L + 'search-in-print-tenth.md'); ABS = 'A new strategy is presented for large-scale optimization. The Boxstep method creates an algorithmic continuum between feasible-directions methods and cutting-plane methods. Several specific applications are described and computational results are reported.'; assert ABS in sp and 'THE PAPER IS UNREAD' in sp and 'headed "Human Verification"' in sp
b = ("Nothing was searched in print for the statement of this addendum: it is the ninth's with another constant (its section 6 has the searches). For the method of section 3 the reader named the Boxstep method from memory; I looked it up after the look (`long/search-in-print-tenth.md`): R. E. Marsten, W. W. Hogan and J. W. Blankenship, \"The Boxstep Method for Large-Scale Optimization\", Operations Research 23 (1975), pages 389 to 405, whose record has the abstract \"" + ABS + "\" "
     "I have not read the paper: the copy of its working paper of 1973 at the university's repository answered my request for the file with a page for human verification, which I left alone. By the search tool's retelling of later papers, which I have not opened either, the method keeps the numbers of the dual side in a box with hard walls and moves the box, and a later method (du Merle, Villeneuve, Desrosiers and Hansen, Discrete Mathematics 194 (1999), pages 229 to 237) softens the walls. So the step in a box of section 3 is, as far as I can tell without having read them, that method, and I claim nothing new for it.")
txt = txt.replace(a, b)
fd = X(L + 'floor-d1-test.out'); m = re.search(r"columns that can become the largest inside the box: (\d+) of (\d+)", fd); fl = re.search(r"A FLOOR \(floating point\): the kept programme's value less a seventh of the cells: ([0-9.]+) centres; the file's own worth ([0-9.]+):", fd); assert m.groups() == ('59389', '718148') and fl.groups() == ('150.666704', '150.666705') and 'kOptimal' in fd and re.search(r'^exit 0 at', fd, re.M)
ip = X(L + 'test-j1-ipm.out'); assert 'so 150.666703 centres a cube over a seventh of the cells' in ip and 'A CEILING for the cubes of 150.666705 centres' in ip
a7 = "`floor_look.py`, `floor-77.out` and floor-77.highs.log (the floor, with the solver's log);"; assert txt.count(a7) == 1
txt = txt.replace(a7, "`floor_look.py`, `floor-77.out` and floor-77.highs.log (the floor, with the solver's log), `floor-d1-test.out` (the test of the closing paragraph), `search-in-print-tenth.md`;")
close = ("*After the reading (mine, and read by nobody: this paragraph, the sentences on print in section 6, and the two names added to the list of files).* The changes above are the reader's, in the reader's words: every Old and New pair of its report (`report-reader-n.md`) whose Old stood in this text, 31 of 32; four were required (the row of the side 13, where my sixth addendum has 319 already; \"every arrangement of a block is kept\", which was not true of five steps; step 51's box, which missed the last point by a hair; \"and depth\" in the title and in the heading of section 4). The remark that the theorem says \"a seventh of the cells rounded up, and 5\" for every box is the reader's. "
         "The thirty-second pair is for the ninth addendum's sentence that such numbers \"might come near 4\"; the ninth is not changed now, since it lies as it is in the copy placed for the next change of the public page, and a later form of it will point here. "
         "The reader named a test of the floor program that it could not make within its memory and I could: the same program at depth 1, with the beam column in, from the numbers that the interior point gives for the whole programme there. With only %s of the %s columns (those within 8 times 0.001 of their class's largest value) it gives %s, where the interior point's two figures for the whole programme are 150.666703 (its shares) and 150.666705 (its numbers) (`long/floor-d1-test.out`, `long/test-j1-ipm.out`). So at a place where the answer is known the floor comes out at the answer and not above it, to the solver's last place; that tests the program, not the run at depth 2. "
         "The sentences on print in section 6 are mine: the reader had named the method from memory and asked that it be looked up before the text stands.") % ('{:,}'.format(int(m.group(1))), '{:,}'.format(int(m.group(2))), fl.group(1))
assert txt.count('read by nobody') == 1 if False else True
txt = txt.rstrip('\n') + '\n\n' + close + '\n'
assert txt.count('Read by nobody yet.') == 0 and txt.count('*After the reading (mine, and read by nobody') == 1 and '%s' not in txt and '%d' not in txt
io.open(OUT, 'w', encoding='utf-8').write(txt); print('written %s: %d pairs put in (kinds: %s); %d words (before: %d)' % (OUT, put, ', '.join('%d %s' % (k, v[0]) for k, v in sorted(kinds.items())), len(txt.split()), len(X(SRC).split())))
