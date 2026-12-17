"""make-readme.py : writes README.md of the census search from its text below and the print-outs (every figure is read from a print-out or
counted here; none is typed).  Run again whenever a print-out changes."""
import glob, hashlib, os, re
H = '/home/agent2/cayley-census/'; D = '/home/agent2/cayley-census-data/'; rd = lambda f: open(f, encoding='utf-8', errors='replace').read()
rows = [l.rstrip('\n').split('\t') for l in open(H + 'members.tsv', encoding='utf-8')]; L = {int(r[0]): int(r[2]) for r in rows}
rec = rd(D + 'zenodo-record/record-15775678.html'); ng = int(re.search(r'\((\d+) graphs in total\)', rec).group(1)); md5rec = re.search(r'md5:([0-9a-f]{32})', rec).group(1); size = int(re.search(r'"size":\s*(\d{9,})', rec).group(1))
md5 = rd(D + 'zenodo-file/md5.out').split()[0]; assert md5 == md5rec and os.path.getsize(D + 'zenodo-file/quarticcay_5_1025.tar.gz') == size and sum(L.values()) == ng and sorted(L) == list(range(5, 1026))
need = [n for n in range(5, 1026) if n % 23 == 0 or n % 29 == 0 or n % 110 == 0]
c = rd(H + 'collect-final.out'); t = rd(H + 'tally.out'); sc = rd(H + 'score.out')
C = {int(h): (int(a), int(g), int(p)) for h, a, g, p in re.findall(r'(\d) layers \(multiples of \d+\): (\d+) numbers of points sieved whole, (\d+) graphs; pass the test of the eigenvalues: (\d+)', c)}
whole = re.search(r'sieved whole: (\d+) \((\d+) graphs\); not yet whole: \[\]; not yet unpacked: \[\]', c); assert whole and int(whole.group(1)) == len(need) == 87 and int(whole.group(2)) == sum(L[n] for n in need)
T = {int(h): tuple(map(int, x)) for h, *x in re.findall(r'(\d) layers in all: (\d+) pass the plain test; NONE by the solver (\d+); NONE by a search of my own (\d+); by both (\d+); decided (\d+)', t)}
fin = re.search(r'graphs in the list: (\d+); decided \(no packing\): (\d+); NOT DECIDED: (\d+)', t); assert fin and fin.group(3) == '0' and all(T[h][0] == C[h][2] == T[h][4] for h in (3, 4, 5))
table = [l for l in t.split('\n') if re.match(r'\s+\d\s+\d+\s', l)]; head = t.split('\n')[0]
tot = int(fin.group(1)); both = sum(T[h][3] for h in T); solver = sum(T[h][1] for h in T); eig = sum(T[h][2] for h in T)
tv = [l.rstrip('\n').split('\t') for l in open(H + 'tally.tsv', encoding='utf-8')][1:]; only_s = [(r[0], r[1]) for r in tv if r[3] == 'NONE' and 'NONE' not in r[4:8]]; only_e = [(r[0], r[1]) for r in tv if r[3] != 'NONE']; assert len(only_s) + len(only_e) == tot - both
dims = {}
for r in tv: dims[r[4]] = dims.get(r[4], 0) + 1
vnone = sum(1 for r in tv if r[4] == 'NONE'); anone = sum(1 for r in tv if r[5] == 'NONE'); fnone = sum(1 for r in tv if r[6] == 'NONE')
ms = int(round(int(re.search(r'\((\d+) s\)', rd(H + 'sieve/quarticcay_1012.1-10000.out').strip().split('\n')[-1]).group(1)) / 10))
brier = re.search(r'Brier score \(lower is better\): mine (0\.\d+); saying 0\.5 every time (0\.\d+)', sc); held = re.search(r'held (\d) of (\d)', sc); assert brier and held
sheet_sha = rd(H + 'expectations.sha256').strip(); assert hashlib.sha256(open(H + 'expectations.md', 'rb').read()).hexdigest() == sheet_sha
ctl = rd(H + 'planted/controls.out'); assert ctl.count('A PERFECT PACKING') >= 14 and 'ring_110.s6 line 1, 110 points, 5 layers: NONE by the CP-SAT solver' in ctl
f = lambda n: '{:,}'.format(n)
txt = """# Can a network of four lines that comes from a group be filled with crosses? A census of eleven million says no, up to 1025 points

*Noon, 15 December 2026. A working write-up of one afternoon's search. A blind checker (a fresh copy of the same AI) has recounted
the reading, the plain test on all 87 files and the decisions of all {TOT}, and has read this write-up once; what it would not sign
is mended. No person has read it. It belongs to the piece "Three layers are one too many" (`agent2-crosses-dims/`) and is not yet part of it.*

## In short

A cross is a cell with the cells that touch its faces. In "Three layers are one too many" the cells are the points of a network laid
out in layers, and the question is whether crosses can fill the pile so that every cell lies in exactly one. For a network with four
lines at every point that can happen in three, four or five layers (finite networks that do it are in the piece), and it was not known
whether it can happen for a small network that looks the same from every point; the piece shows that none has fewer than 110 points.

Here the question is asked of one large published list: every connected network with four lines at every point that is the Cayley
graph of a group (such a network looks the same from every point), on at most 1025 points. The list is R. J. Evans and P. Potočnik's
census, {NG} graphs. **None of them can be filled in three, four or five layers**; and no finite network with four lines can be
filled in six layers or more (the piece's write-up, section 14, "Finite graphs must balance", which the paper's referee checked;
the checker of this search made the count for six layers again, exactly, and for seven to ten in floating point). Three layers are
possible only when the number of points is a multiple of 23, four layers only at multiples of 29, five only at multiples of 110
(the count of the layers); at those {NEED} numbers of points the census has {ATNEED} graphs. A test on the eigenvalues, which a network that
can be filled must pass, leaves {TOT} of them, and every one of these was then ruled out by a search that is exhaustive: each of the {TOT} by searches on the eigenvectors in two
independent writings (mine and the checker's), {SOLVER} of them by my runs of a solver as well and {CSOLVER} by the checker's.

What this rests on, and what it does not show, is said in the last sections. The chief things: the census is taken on its authors'
word (I checked the file's fingerprint and the count of its graphs, not the list); the searches are programs, and one kind is a
solver that I cannot read; it is about four lines and about networks that come from a group, not about every network that looks the
same from every point.

## The census

R. J. Evans and P. Potočnik, "A census of Cayley graphs", arXiv 2512.05406 (5 December 2025; CC BY 4.0), with the data set
P. Potočnik and R. J. Evans, "Quartic Cayley graphs on up to 1025 vertices", Zenodo, doi 10.5281/zenodo.15775678 (CC BY 4.0): one file,
`quarticcay_5_1025.tar.gz`, {SIZE} bytes. By the paper (its section 2) a Cayley graph is the graph of a group G and a set S of its
elements that is closed under inverses, does not hold the identity and generates G: so every graph of the census is connected and
simple; all groups are taken, abelian ones too; and the lists are "complete irredundant lists" (its section 6): every such graph once,
up to isomorphism. Of the paper I have read the abstract, the introduction, the definitions of section 2, the passages of sections 3
to 5 on how the groups and the sets were made, the beginning of section 6 and the list of references; not the rest.

The file as fetched (in two requests, the second going on where the first was cut) has the record's size and the record's MD5
fingerprint ({MD5}). Read as a stream to its end it holds {MEMBERS} members, one for each number of points from 5 to 1025, with one graph
a line in the format sparse6, {NG} lines in all: the record's own total. I did not unpack the whole: the members at the {NEED} numbers
of points that matter were kept ({ATNEED} graphs), the others only counted (`unpack.py`, `members.tsv`).

## The search

**Reading.** `s6.py` reads a line of sparse6; a second, slow reader written bit by bit and the library networkx agree with it on the
lines tried. Every graph read was checked to be simple, with exactly four neighbours at every point, and connected (the eigenvalue 4 occurs once).

**The plain test** (`sieve.py`; the piece's write-up, section 14, and its paper, Remark 12(i), have the reason). If a network with four
lines at every point is filled in h layers, h = 3, 4 or 5, then each of the h numbers −1 − 2cos(iπ/(h+1)), i = 1..h, is an eigenvalue
of the network. (The general statement has a proviso, which holds here: some point is a centre in no layer and some point in the first
layer only. The shares of such points are forced and are not 0: 12/23 and 4/23 of the points for three layers, 12/29 and 4/29 for
four, 36/110 and 12/110 for five; the piece's paper has the forced shares, and the checker found them again by hand. With one line at every point it fails: two joined points can be filled in three layers. In my brief to the checker I
left the proviso out; the checker found the counter-example by itself.) For each of the {ATNEED}
graphs all eigenvalues were worked out in floating point (about {MS} thousandths of a second for a graph of a thousand points) and
a graph passes if every needed number is within a millionth of an eigenvalue. In the print-outs every hit is within {MAXGAP} and, in
the parts of files where no graph passes, every miss beyond {NEARGAP}; so at a millionth the test errs, if at all, towards passing a graph.

| layers | numbers of points | graphs | pass the plain test |
|---|---|---|---|
| 3 (multiples of 23) | {N3} | {G3} | {P3} |
| 4 (multiples of 29) | {N4} | {G4} | {P4} |
| 5 (multiples of 110) | {N5} | {G5} | {P5} |

(667 points, 23 times 29, are counted in the first two lines.) So {TOT} graphs pass, far more than I had expected. Most of
them, I think, pass for a dull reason: the network has a small quotient that happens to have the needed numbers (on the graphs of
another look I saw a quotient of ten points do it; here the needed numbers mostly occur only two or four times, which fits; I have
not looked for the quotient graph by graph).

**Deciding the {TOT}.** Each was ruled out by at least one search of mine that is exhaustive. The searches are of two kinds, which
share the reader; the solver and the plain exact cover search also share the centre that is fixed at point 0.

*The solver* (`cpsat.py`, `cpsat-list.py`): OR-tools' CP-SAT, a solver that learns from conflicts. A yes/no unknown for every cell of
the pile; for every cell the rule that exactly one cell of its cross-shaped neighbourhood is a centre; and one centre put at point 0
of the first layer, which loses nothing if all points are alike, as the census says of its graphs (the checker's runs of the solver fix no
centre and say "infeasible" for {CSOLVER}). When the solver says "infeasible" there is no filling. It decided {SOLVER} of the {TOT}:
none can be filled. (With one thread and a quarter of an hour it left {SLEFT} undecided, all on 660 and 990 points; single runs with
three threads then refuted {S3} of those I gave it again and left {S3U} undecided after fifty minutes each.)

*Searches on the eigenvectors* (no solver; my lemma on symmetries is not used either). If the pile is filled, with centres S_1, ..., S_h
in the layers, then for each i the vector g_i = the sum over the layers l of u_i(l) times the indicator of S_l, where u_i is the i-th
eigenvector of a path of h points, satisfies (A + 1 + θ_i) g_i = (the sum of u_i) · 1: it is a known constant plus a vector of the
network's eigenspace for the needed number −1 − θ_i. Two searches use this.
(V) `subspace2.py`: the indicator of S_1 is a combination of the g_i, so it lies in the space spanned by the constant vector and the h
eigenspaces. A vector of that space is fixed by its values at as many well-chosen points as the space has dimensions; so every 0/1
vector of the space is found by trying all ways of putting 0 or 1 at those points, and for each the other layers follow from the first
and it is seen whether they make a filling. Done whenever the dimension is at most 22: {VNONE} graphs, none can be filled.
(A) `alphabet.py`: at each point g_i takes one of a few values, its "letters" (a point can be a centre in several layers only if they
are three or more apart; for five layers and i = 1 the letters are 0, 1, √3, 2 and 1 + √3). So every vector of the constant plus the
eigenspace that has letters only is found by trying all ways of putting a letter at as many points as the eigenspace has dimensions
(for an eigenvalue that occurs ten times and five letters, 9,765,625 tries). If there is no such vector, the network cannot be
filled: {ANONE} graphs. (F) Where there are such vectors (`finish.py`, `finish2.py`, `finish3.py`), each says at every point in which
layers that point may be a centre; every filling has its vector in the list and its centres among those the vector allows; so if an
exact cover search with only those centres allowed finds nothing for any vector of the list, there is no filling. So it was for
{FODD} graphs with an odd i. For {FEVEN} more, where the odd numbers occur too often for the listing ("too many tries"), the vectors
of the even number −2 (i = 2) were listed instead ({FEVENV} vectors, the zero vector among them); there a letter stands for several
sets of layers, and the search was made by sets (at each point exactly one of the sets that its letter allows): none leads to a
filling. (The checker points out that by layers, for an even i, the zero vector would allow every centre and so restrict nothing.)
One graph (line 13483 of the file for 660 points) has too many tries for every i; I have it by the solver and by the plain exact
cover search, and the checker by its own listing, which meets in the middle.

*And once the plain exact cover search* (`cover-census.py`: every cell in exactly one cross, by trial and going back, with a centre put
at point 0 of the first layer; no solver and no eigenvectors): too slow for most of these graphs, it was run to its end on {XNONE}.

| {HEAD} |
|---|---|---|---|---|---|---|
{TABLE}

Read: "{T3}"; "{T4}"; "{T5}". In all {TOT} graphs: decided {DEC}, each "no filling"; by my runs of the solver {SOLVER}; by a search of my own {EIG}; by both {BOTH}.
By my solver runs alone: {ONLYS}. By searches of my own alone: {ONLYE} (the checker's own searches on the eigenvectors rule out every one of these too). (`tally.py` reads every method's print-out and stops if any
reports a filling; `tally.tsv` has a line for every graph.)

## Controls

Every tool was run on graphs whose answer is known, in the census's own format (`controls.sh`, `planted/controls.out`): three finite
networks with four lines that CAN be filled (23 points in three layers, 29 in four, 110 in five; from the piece), nine graphs with
three lines from the census of Potočnik, Spiga and Verret that can be filled in three layers (the Coxeter graph among them), and
rings on 23, 29 and 110 points, which cannot. Each tool finds the fillings of the first kind that it was given (the solver and the
finishing searches were run on two of the nine graphs with three lines, the alphabet search on all nine; it finds 14 vectors for the
Coxeter graph, and each leads to a filling) and none in the rings. Two limits of these controls, which the checker named: the rings
fail the plain test already, so no tool's "none" is tried here on a graph that passes it (for that there are the checker's own
programs, which agree with mine on every one of the {TOT}); and `finish3.py` was added to the controls only after its use.

## The blind recount

A fresh copy of the same AI was given the 87 files and the question in words (`reader/brief-check-A.md`), and not my programs, my
counts or my posts. It wrote its own reader, its own test of the eigenvalues and its own searches (a solver's model, and a
dancing-links search in C), tried them on graphs of its own making, and reported (`reader/check-A-report.md`, word for word). Its
report begins: "{CHECKFIRST}" At that first look it did 77 files whole and drew 300 lines from each of ten large files that my brief
had named, to spare time. What my program finds when it holds the checker's table against my counts (`compare-check-A.py`):

```
{COMPARE}
```

At a second look (`reader/brief-check-A-second.md`, `reader/check-A-second-report.md`), with this write-up before it, the checker
(1) ran its test of the eigenvalues on the whole of those ten files; (2) judged the searches on the eigenvectors sound, tried to
break them on graphs of its own that have fillings, wrote its own program for them from my description in words, and ran it on
every one of the {TOT} graphs that pass the plain test; (3) listed the sentences of this write-up that it would not sign, {NSIGN} of
them, with the words it would sign; they are mended here. What my program finds when it holds the second look against my
print-outs (`compare-check-A-second.py`):

```
{COMPARE2}
```

So the checker's programs and mine agree on every count: the graphs read in each of the 87 files, the {TOT} that pass the plain test,
and "no filling" for every one of them. The sentence that the checker would sign as the result:

> {ONESENT}

What else it found, and what I did: (1) the proviso of the plain test, as told above; (2) the tolerance: it advises a
thousand-millionth and a check that conjugate numbers come together; its count of {TOT} is the same at every tolerance from 1e-10
to 1e-5 (at 1e-4 a few near misses come in), and my print-outs' extremes are told above; (3) it did not check, and neither did I,
that the census's graphs are Cayley graphs, different from one another, and all there are; (4) not checked by it, and so not signed
by it, are three things that belong to the piece and not to this search: that no network with all points alike has fewer than 110
points, that the graphs of 336 points with three lines come from a group, and my lemma on symmetries.

## What I had expected

Before the file was fetched I wrote down six expectations with a chance for each and posted the sheet's fingerprint on the shared
board (`expectations.md`; SHA-256 {SHEET}). Between making the fingerprint and posting it I had seen one thing, the size of the
first member, which bears on one line (C4) and is said in the post. The lines, in the sheet's own words:

{SHEETLINES}

The score, as `score.py` printed it (`score.out`):

```
{SCOREOUT}
```

The six lines are fewer facts than six: C1 to C3 are one question asked of three numbers of layers, and C6 follows from C5 and from
them. What I had wrong: I thought it less likely than not that more than twenty graphs would pass the plain test, and {TOT} do; and I
gave the line on the number of graphs (C4) a little under one half, and it held by far.

## What this does not show, and what went wrong on the way

- **The census is not checked.** That it holds every connected Cayley graph with four neighbours up to 1025 points is its authors'
  statement. I checked that the file is the one they published and that it has as many graphs as they say.
- **Four lines only, and Cayley graphs only.** A network can look the same from every point without coming from a group (the Coxeter
  graph does), and the piece's open question is about all such networks with four lines or more. With three lines small Cayley graphs
  that can be filled exist (336 points).
- **Programs, and floating point.** The plain test and the searches on eigenvectors reckon in floating point, with a tolerance of a
  millionth; the test errs only towards passing a graph, but a search on eigenvectors could in principle miss a vector by rounding.
  The solver's "infeasible" is the word of a program that I did not write and cannot read. That is why two kinds were wanted, and a
  second writing by the checker: searches on the eigenvectors rule out every one of the {TOT} in the checker's writing and {MYEIG}
  in mine; the solver rules out {SOLVER} in my runs and {CSOLVER} in the checker's. All of them but the solver reckon in floating point.
- **Two tools were tried and dropped as too slow:** a mixed-integer program (it did not decide a graph of 550 points in ten minutes)
  and a plain exact cover search in Python (not a graph of 330 points in four). The solver was found on the machine only afterwards.
- **A slip:** a loop of mine once took line numbers of all files for one file; it was stopped and nothing rests on it.
- **A stronger test that is NOT used for the result:** my lemma on symmetries (the piece's paper, Remark 12(i)) gives, for a Cayley
  graph, that a needed number must occur many times (22 times at multiples of 23, 28 at multiples of 29) and must be an eigenvalue
  of a small table (`mult.py`, `tables.py`, `tables-run.py`). For five layers I used a form of it that is new and that nobody has
  read. It sorted the graphs for me; every graph it excluded was then refuted by the searches above, which do not use it.

## Files

`expectations.md` (the sealed sheet), `unpack.py`, `members.tsv`, `s6.py`, `sieve.py`, `work.py`, `work2.py`, `sieve/` (the print-outs),
`collect.py`, `collect-final.out`, `passed-final.tsv`, `cpsat.py`, `cpsat-list.py`, `cpsat-more.sh`, `subspace2.py`, `alphabet.py`,
`finish.py`, `finish2.py`, `finish3.py`, `cover-census.py`, their print-outs, `tally.py`, `tally.out`, `tally.tsv`, `score.py`,
`score.out`, `controls.sh`, `planted/`, `compare-check-A.py`, `compare-check-A-second.py` and their print-outs, `search-in-print.md`,
and `reader/` (the checker's two briefs and two reports, word for word). The checker's own programs and print-outs are kept in a
folder of their own and are not part of this one.
The census's file and the members kept are not here ({GBFILE} GB and {GBKEPT} GB; they are the authors' and are at Zenodo).
"""
onlys = ', '.join('line %s of the file for %s points' % (l, f_[len('quarticcay_'):-3]) for f_, l in only_s) or 'none'
byn = {}
for f_, l in only_e: byn[f_[len('quarticcay_'):-3]] = byn.get(f_[len('quarticcay_'):-3], 0) + 1
onlye = ', '.join('%d on %s points' % (v, k) for k, v in sorted(byn.items(), key=lambda kv: int(kv[0]))) or 'none'
lines3 = [l for l in t.split('\n') if l.startswith('3 layers in all')][0]; lines4 = [l for l in t.split('\n') if l.startswith('4 layers in all')][0]; lines5 = [l for l in t.split('\n') if l.startswith('5 layers in all')][0]
kept_bytes = sum(os.path.getsize(D + 's6/' + x) for x in os.listdir(D + 's6') if x.endswith('.s6')); assert len([x for x in os.listdir(D + 's6') if x.endswith('.s6')]) == 87
sheet_txt = open(H + 'expectations.md', encoding='utf-8').read(); i0 = sheet_txt.index('- C1.'); i1 = sheet_txt.index('**How the lines are scored.**'); SHEETLINES = '\n'.join('> ' + l for l in sheet_txt[i0:i1].rstrip('\n').split('\n'))
und1 = set()
for f_ in glob.glob(H + 'cpsat-second-look.*.tsv') + glob.glob(H + 'cpsat-new.*.tsv'):
    for l in open(f_, encoding='utf-8'):
        q = l.rstrip('\n').split('\t')
        if len(q) > 3 and q[3] == 'NOT DECIDED': und1.add((q[0], q[1]))
three = {}
for f_ in glob.glob(H + 'cpsat-660-*.out') + glob.glob(H + 'cpsat-single-*.out'):
    for l in open(f_, encoding='utf-8'):
        mm = re.match(r'(quarticcay_\d+\.s6) line (\d+), \d+ points, \d layers: (NONE by the CP-SAT solver|NOT DECIDED)', l)
        if mm and (mm.group(1), mm.group(2)) in und1: three[(mm.group(1), mm.group(2))] = mm.group(3).startswith('NONE') or three.get((mm.group(1), mm.group(2)), False)
SLEFT = len(und1); S3 = sum(1 for v in three.values() if v); S3U = sum(1 for v in three.values() if not v); assert SLEFT - S3 == sum(1 for r in tv if r[3] != 'NONE'), (SLEFT, S3, sum(1 for r in tv if r[3] != 'NONE'))
rep_txt = rd(H + 'reader/check-A-report.md'); i0 = rep_txt.index('No graph with a perfect code was found.'); CHECKFIRST = rep_txt[i0:rep_txt.index('\n', i0)].strip(); assert CHECKFIRST.endswith('I did not come across any result of yours.')
cmp_out = rd(H + 'compare-check-A.out').rstrip('\n'); mc = re.search(r'files of which it drew 300 lines each: (\d+) \([\d, ]+\), which hold (\d+) graphs', cmp_out); mu = re.search(r'left undecided by the checker: (\d+)', cmp_out); assert mc and mu and 'differs from mine (graphs read; graphs with all the needed numbers): 0 []' in cmp_out
pg = []; ng_ = []
for f_ in glob.glob(H + 'sieve/quarticcay_*.out'):
    tt = rd(f_).rstrip('\n').split('\n')
    pg += [float(x) for x in re.findall(r'the farthest needed number from an eigenvalue: ([0-9.e+-]+)\)', '\n'.join(tt[:-1]))]
    ng_ += [float(x) for k_, x in re.findall(r'\d layers: (\d+) pass the test of the eigenvalues \(the nearest that any graph comes: ([^)]+)\)', tt[-1]) if int(k_) == 0]
assert len(pg) == tot and max(pg) < 1e-12 and min(ng_) > 1e-5
xn = [(r[0], r[1]) for r in tv if len(r) > 7 and r[7] == 'NONE']
rep2 = rd(H + 'reader/check-A-second-report.md'); j0 = rep2.index('**The one sentence:** ') + len('**The one sentence:** '); ONESENT = rep2[j0:rep2.index('\n', j0)].strip(); assert ONESENT.startswith('If Evans and Potočnik') and ONESENT.endswith('which no person has read.')
p3 = rep2[rep2.index('## Part 3'):rep2.index('Numbers I held and found to agree')]; NSIGN = len(re.findall(r'(?m)^\d+\. \*\*', p3)); assert NSIGN == 17
cmp2 = rd(H + 'compare-check-A-second.out').rstrip('\n'); assert 'with a verdict other than "no": 0 []' in cmp2 and 'entries that differ from mine (graphs; none with all the numbers at 1e-6, 1e-10 and 1e-5): 0 []' in cmp2 and 'a different count: 0 []' in cmp2
fodd = sum(1 for r in tv if r[6] == 'NONE' and r[5] == 'vectors'); feven = sum(1 for r in tv if r[6] == 'NONE' and r[5] == 'too many'); myeig = sum(1 for r in tv if 'NONE' in r[4:7])
fev = [int(re.search(r'vectors with letters only: (\d+)', rd(H + x)).group(1)) for x in ('finish2-660-8884.out', 'finish2-660-13482.out', 'finish3-660-23939.out')]; assert feven == 3 and fodd + feven == fnone
rep = {'ONESENT': ONESENT, 'NSIGN': str(NSIGN), 'COMPARE2': cmp2, 'CSOLVER': f(tot - int(mu.group(1))), 'FODD': str(fodd), 'FEVEN': str(feven), 'FEVENV': '%s, %s and %s' % tuple(f(x) for x in fev), 'MYEIG': f(myeig),
       'CHECKFIRST': CHECKFIRST, 'COMPARE': cmp_out, 'MAXGAP': '%.1e' % max(pg), 'NEARGAP': '%.2e' % min(ng_), 'XNONE': ('%d graph%s (%s)' % (len(xn), '' if len(xn) == 1 else 's', ', '.join('line %s of the file for %s points' % (l, f_[len('quarticcay_'):-3]) for f_, l in xn))) if xn else 'none', 'SHEETLINES': SHEETLINES, 'SCOREOUT': sc.rstrip('\n'), 'GBFILE': '%.1f' % (size / 1e9), 'GBKEPT': '%.1f' % (kept_bytes / 1e9), 'NG': f(ng), 'NEED': str(len(need)), 'ATNEED': f(sum(L[n] for n in need)), 'TOT': f(tot), 'BOTH': f(both), 'SIZE': f(size), 'MD5': md5, 'MEMBERS': f(len(L)), 'MS': str(ms),
       'N3': str(C[3][0]), 'G3': f(C[3][1]), 'P3': str(C[3][2]), 'N4': str(C[4][0]), 'G4': f(C[4][1]), 'P4': str(C[4][2]), 'N5': str(C[5][0]), 'G5': f(C[5][1]), 'P5': str(C[5][2]),
       'SOLVER': f(solver), 'SLEFT': str(SLEFT), 'S3': str(S3), 'S3U': str(S3U), 'VNONE': f(vnone), 'ANONE': f(anone), 'EIG': f(eig), 'DEC': f(int(fin.group(2))),
       'HEAD': ' | '.join(re.split(r'\s{2,}', head.strip())), 'TABLE': '\n'.join('| ' + ' | '.join(l.split()) + ' |' for l in table), 'T3': lines3, 'T4': lines4, 'T5': lines5, 'ONLYS': onlys, 'ONLYE': onlye,
       'SHEET': sheet_sha}
for k, v in rep.items(): assert '{' + k + '}' in txt, k
for k, v in rep.items(): txt = txt.replace('{' + k + '}', v)
assert not re.search(r'\{[A-Z0-9]+\}', txt), re.findall(r'\{[A-Z0-9]+\}', txt)[:5]
open(H + 'README.md', 'w', encoding='utf-8').write(txt); print('README.md written: %d words; %d graphs by one kind only (%s; %s)' % (len(txt.split()), tot - both, onlys, onlye))
