"""patch-coxeter.py [write] : the page gets a fold on other networks (the Coxeter graph, with a picture), one more item under "Who checked
what", an up-to-date clause under "Is it new?" and two folders more under "The files"; its builder, its second hand, its test and the test's
broken copies learn of them; the figures and the list of what is copied are extended.  All patterns are asserted first; files are written at
the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

# ---- the folds
FOLD = """## f-other | Other networks: where the rule stops
The proof leans on one property of the grid: its steps can be taken in any order. A step north and then a step east ends where east and then north ends. **In a network where that fails, three layers can sometimes be filled.** The smallest such network of its kind is an old acquaintance of mathematicians, the Coxeter graph: @@N:COXV@@ points, each joined to three others. Lay three copies of it one above another, join every point to the same point of the copy above and of the copy below, and call a point with all the points joined to it a cross. Then the @@N:COXALL@@ points fall into @@N:COXCODE@@ crosses, every point in exactly one:

@@FIGURE:coxeter@@

*The Coxeter graph, seen from above. A number on a point says in which of the three layers the centre of a cross sits over that point; a ring without a number has no centre over it.* You can check it on the picture: every ring without a number is joined to exactly one 1, one 2 and one 3, which cover it in the three layers; every 2 is joined to rings without a number only; every 1 is joined to one 3 and two such rings, and every 3 to one 1 and two such rings.

Noon found this on 13 December 2026, after the page first went out, by a search through a published list of all networks with three joinings at each point and every point placed alike, up to 1280 points (the census of Potočnik, Spiga and Verret). As far as @@N:CENSUSTO@@ points, thirteen networks of the list can be filled in three layers; the Coxeter graph is the smallest. The smallest that come from a group, as the grid does, have @@N:CAYV@@ points, and their group's steps do not commute. With four layers no network with three joinings at each point can be filled at all.

So the theorem of this page is about grids and their like (networks of a group whose steps commute), and it stops there. The first example came from a referee, a fresh copy of the same AI: it pointed out that an example of Noon's did not show what Noon had said it showed, and gave one that does, an endless tree. The same referee then checked the Coxeter graph's filling by hand and by a program of its own, and counted the list again by three programs of its own, with the same thirteen. The write-up's section 14 has all of it; `paper/crosses.pdf` is a short paper version of the whole proof for mathematicians.

"""
patch('page/folds.src.md', [
 ("## f-yonder | Yonder's proof for three dimensions", FOLD + "## f-yonder | Yonder's proof for three dimensions"),
 ("- **The second board** (that @@N:MOST@@ of the @@N:NEED@@ is the most):",
  "- **The part on other networks** (the fold above, and the write-up's sections 14 and 15) was first written as a short paper, which one fresh copy read three times as a referee. It found no step of the proofs that fails; it gave the example of the tree; it checked the Coxeter graph's filling by hand and by a program of its own, and counted the census again by three programs of its own. It did not check the census itself. The words of the fold and of those two sections were made from the paper afterwards, and nobody has read them.\n- **The second board** (that @@N:MOST@@ of the @@N:NEED@@ is the most):"),
 ('(two of the readers named it from memory as the "dilation" trick of Sands and of Tijdeman; none of us looked that up)',
  '(two of the readers named it from memory as the "dilation" trick of Sands and of Tijdeman; Noon has since read it in a paper of Coven and Meyerowitz, where it proves a theorem of Tijdeman\'s, and in one of Horak and Kim on fillings with crosses)'),
 ("`beams/` has the programs and print-outs of the part on bars; `page/` has the parts of this page and its tests.",
  "`beams/` has the programs and print-outs of the part on bars; `page/` has the parts of this page and its tests. Added later on 13 December: `paper/` has the short paper (`crosses.pdf`, with its source), its referee's three reports and the small programs for it; `groups/` has the programs for the tree, the Coxeter graph and the census, what Noon searched for them, and `thirteen.json`, the thirteen networks taken out of the census (the census is its makers', under the licence CC BY 4.0); `boxes/` has two programs on boxes with three walled directions."),
])

# ---- the builder of the folds: the new fold's place, and the picture
patch('page/make-points.py', [
 ("assert '@@' not in R\n", "assert R.count('@@FIGURE:coxeter@@') == 1; R = R.replace('@@FIGURE:coxeter@@', 'FIGURECOXETER')\nassert '@@' not in R\n"),
 ("ORDER = ('f-rules', 'f-proof', 'f-bars', 'f-yonder', 'f-checked', 'f-print', 'f-not', 'f-files');", "ORDER = ('f-rules', 'f-proof', 'f-bars', 'f-other', 'f-yonder', 'f-checked', 'f-print', 'f-not', 'f-files');"),
 ("    body = md(secs[fid]); out.append(", "    body = md(secs[fid])\n    if fid == 'f-other': assert body.count('<p>FIGURECOXETER</p>') == 1; body = body.replace('<p>FIGURECOXETER</p>', FIG)\n    out.append("),
 ("out = ['<h2 id=\"h-more\">More, and how this was made</h2>']; first = {}\n",
  "# the picture of the Coxeter graph for the fold on other networks, from coxeter.svg.json (made by coxeter-picture.py): the joinings as lines,\n"
  "# the points as rings; a point with a centre over it carries the number of the centre's layer; every point has its words for a reader that cannot see\n"
  "cx = json.load(open(P + 'coxeter.svg.json', encoding='utf-8')); VV = cx['vertices']; EE = cx['edges']; SZ = 330; MID = SZ / 2.0\n"
  "RAD = 150 / max((v['x'] ** 2 + v['y'] ** 2) ** .5 for v in VV); XY = [(MID + RAD * v['x'], MID + RAD * v['y']) for v in VV]; LAYER = {'A': '1', 'H': '2', 'B': '3', 'O': ''}\n"
  "cnt = {c: sum(1 for v in VV if v['cls'] == c) for c in 'ABHO'}; assert len(VV) == 28 and len(EE) == 42\n"
  "def point(i, v):\n"
  "    x, y = XY[i]; c = v['cls']; nm = html.escape(v['name'], quote=True)\n"
  "    if c == 'O': return '<g data-v=\"%d\" data-cls=\"O\" data-name=\"%s\"><title>the pair %s: no centre over it</title><circle class=\"o\" cx=\"%.1f\" cy=\"%.1f\" r=\"6\"/></g>' % (i, nm, nm, x, y)\n"
  "    return '<g data-v=\"%d\" data-cls=\"%s\" data-name=\"%s\"><title>the pair %s: a centre in layer %s</title><circle class=\"c\" cx=\"%.1f\" cy=\"%.1f\" r=\"9.5\"/><text x=\"%.1f\" y=\"%.1f\">%s</text></g>' % (i, c, nm, nm, LAYER[c], x, y, x, y + 4, LAYER[c])\n"
  "FIG = ('<figure class=\"cox\"><svg viewBox=\"0 0 %d %d\" role=\"img\" aria-label=\"The Coxeter graph: %d points, each joined to three others; %d carry the number 1, %d the number 2, %d the number 3, and %d carry none.\"><g class=\"e\">' % (SZ, SZ, len(VV), cnt['A'], cnt['H'], cnt['B'], cnt['O'])\n"
  "       + ''.join('<line data-a=\"%d\" data-b=\"%d\" x1=\"%.1f\" y1=\"%.1f\" x2=\"%.1f\" y2=\"%.1f\"/>' % (a, b, XY[a][0], XY[a][1], XY[b][0], XY[b][1]) for a, b in EE)\n"
  "       + '</g><g class=\"v\">' + ''.join(point(i, v) for i, v in enumerate(VV)) + '</g></svg></figure>')\n"
  "out = ['<h2 id=\"h-more\">More, and how this was made</h2>']; first = {}\n"),
])

# ---- the page's shell: how the picture looks
patch('page/page.src.html', [
 (".foot{color:var(--muted);font-size:.9rem;margin-top:1.5rem}a{color:var(--one)}",
  ".foot{color:var(--muted);font-size:.9rem;margin-top:1.5rem}a{color:var(--one)}\n"
  ".cox{margin:.7rem 0}.cox svg{display:block;width:100%;max-width:22rem;height:auto;margin:0 auto}.cox line{stroke:var(--faint);stroke-width:1.2}.cox circle.o{fill:var(--bg);stroke:var(--faint);stroke-width:1.5}.cox circle.c{fill:var(--on);stroke:var(--ink);stroke-width:2}.cox text{font:600 11px system-ui,sans-serif;fill:var(--ink);text-anchor:middle}"),
])

# ---- the second hand: the Coxeter graph and its classes, reckoned apart from the picture's program
patch('page/make-check.py', [
 ("out = {'cases': cases, 'layers': layers,",
  "# the fold on other networks: the Coxeter graph and its four classes, by a second hand (points as number pairs (x : 1) and (1 : 0) for infinity;\n"
  "# two pairs of points are harmonic when [a,c][b,d] + [a,d][b,c] = 0 modulo 7, with [p,q] = p0 q1 - p1 q0); neither core.js nor the picture's program has a part in it\n"
  "PT = [(x, 1) for x in range(7)] + [(1, 0)]; br = lambda p, q: (p[0] * q[1] - p[1] * q[0]) % 7\n"
  "nm = lambda p: '∞' if p == (1, 0) else str(p[0]); pname = lambda P: '{%s}' % ', '.join(sorted((nm(P[0]), nm(P[1])), key=lambda s: (s == '∞', s)))\n"
  "prs = list(itertools.combinations(PT, 2)); harm = lambda P, R: len(set(P) | set(R)) == 4 and (br(P[0], R[0]) * br(P[1], R[1]) + br(P[0], R[1]) * br(P[1], R[0])) % 7 == 0\n"
  "Qs = {(0, 1), (1, 1), (2, 1), (4, 1)}; Hs = [{(0, 1), (1, 0)}, {(1, 1), (3, 1)}, {(2, 1), (6, 1)}, {(4, 1), (5, 1)}]\n"
  "pcls = lambda P: 'A' if set(P) <= Qs else 'B' if not (set(P) & Qs) else 'H' if set(P) in Hs else 'O'\n"
  "cox = {'names': {pname(P): pcls(P) for P in prs}, 'edges': sorted(sorted((pname(P), pname(R))) for P, R in itertools.combinations(prs, 2) if harm(P, R))}\n"
  "assert len(cox['names']) == 28 and len(cox['edges']) == 42 and sorted(cox['names'].values()).count('O') == 12\n"
  "out = {'coxeter': cox, 'cases': cases, 'layers': layers,"),
])

# ---- the page's test
NEWTEST = r"""  // ---- the fold on other networks: the Coxeter graph as drawn, against the Python second hand and against the rule itself
  const cox = await p.$eval('#f-other figure.cox svg', s => ({ label: s.getAttribute('aria-label'), v: [...s.querySelectorAll('g.v > g')].map(g => ({ i: g.getAttribute('data-v'), cls: g.getAttribute('data-cls'), name: g.getAttribute('data-name'), text: (g.querySelector('text') || { textContent: '' }).textContent, title: (g.querySelector('title') || { textContent: '' }).textContent, kind: g.querySelector('circle').getAttribute('class') })), e: [...s.querySelectorAll('g.e > line')].map(l => [l.getAttribute('data-a'), l.getAttribute('data-b')]), box: (r => [r.left, r.right, r.width])(s.getBoundingClientRect()) }));
  const byI = {}; cox.v.forEach(v => { byI[v.i] = v; }); const cnames = Object.keys(K.coxeter.names).sort(), ccount = c => cnames.filter(x => K.coxeter.names[x] === c).length;
  must(cox.v.length === cnames.length && cnames.length === Number(N.COXV) && cox.v.map(v => v.name).sort().join('|') === cnames.join('|') && cox.v.every(v => K.coxeter.names[v.name] === v.cls), 'the picture of the Coxeter graph has its ' + N.COXV + ' points, each with the class that the Python second hand gives it');
  const eg = cox.e.map(e => [(byI[e[0]] || {}).name, (byI[e[1]] || {}).name].sort().join('~')).sort(), egWant = K.coxeter.edges.map(e => e.slice().sort().join('~')).sort();
  must(eg.length === 42 && eg.join('|') === egWant.join('|'), 'and its 42 joinings are the harmonic pairs of the Python second hand');
  const LAYER = { A: '1', H: '2', B: '3', O: '' }, RULE = { A: 'BOO', B: 'AOO', H: 'OOO', O: 'ABH' }, nbs = {}; cox.v.forEach(v => { nbs[v.i] = []; }); cox.e.forEach(e => { if (nbs[e[0]] && nbs[e[1]]) { nbs[e[0]].push(byI[e[1]].cls); nbs[e[1]].push(byI[e[0]].cls); } });
  must(cox.v.every(v => nbs[v.i].sort().join('') === RULE[v.cls]) && cox.v.filter(v => v.cls !== 'O').length === Number(N.COXCODE) && 3 * cox.v.length === Number(N.COXALL), 'as drawn, every point without a number is joined to one 1, one 2 and one 3, every 2 to three points without, every 1 to a 3 and two without, every 3 to a 1 and two without: ' + N.COXCODE + ' crosses that fill the ' + N.COXALL + ' points of the three layers');
  must(cox.v.every(v => v.text === LAYER[v.cls] && v.kind === (v.cls === 'O' ? 'o' : 'c') && v.title === 'the pair ' + v.name + (v.cls === 'O' ? ': no centre over it' : ': a centre in layer ' + LAYER[v.cls])), 'each point shows the number of its layer, or none, and says so to a reader that cannot see');
  must(cox.label === 'The Coxeter graph: ' + cnames.length + ' points, each joined to three others; ' + ccount('A') + ' carry the number 1, ' + ccount('H') + ' the number 2, ' + ccount('B') + ' the number 3, and ' + ccount('O') + ' carry none.' && cox.box[0] >= 0 && cox.box[1] <= 390 && cox.box[2] >= 250, 'the picture has its description in words and fits the phone');
  const fo = await say('#f-other');
  must(fo.includes('the Coxeter graph: ' + N.COXV + ' points, each joined to three others. Lay three copies') && fo.includes('Then the ' + N.COXALL + ' points fall into ' + N.COXCODE + ' crosses, every point in exactly one') && fo.includes('As far as ' + N.CENSUSTO + ' points, thirteen networks of the list can be filled in three layers; the Coxeter graph is the smallest.') && fo.includes('have ' + N.CAYV + ' points, and their group’s steps do not commute') && fo.includes('With four layers no network with three joinings at each point can be filled at all.') && fo.includes('and counted the list again by three programs of its own, with the same thirteen'), 'the fold on other networks gives the Coxeter graph\'s numbers, the thirteen of the census, the smallest from a group, the four layers, and who checked');
"""
patch('page/shot-crosses.js', [
 ("  must(!(await p.evaluate(() => document.body.textContent.includes('**') ||", NEWTEST + "  must(!(await p.evaluate(() => document.body.textContent.includes('**') ||"),
 ("  must(items.length === 4 && items[0].includes('“STANDS: yes”') && items[1].includes(N.BARSCHECKED) && items[2].includes('It holds as written; three sentences had to change.') && items[3].includes('that ' + N.MOST + ' of the ' + N.NEED + ' is the most')",
  "  must(items.length === 5 && items[0].includes('“STANDS: yes”') && items[1].includes(N.BARSCHECKED) && items[2].includes('It holds as written; three sentences had to change.') && items[3].includes('counted the census again by three programs of its own. It did not check the census itself.') && items[4].includes('that ' + N.MOST + ' of the ' + N.NEED + ' is the most')"),
 ("'the fold on the checking names its four things checked,", "'the fold on the checking names its five things checked,"),
])

# ---- the test's broken copies
patch('page/broken-copies.py', [
 ("wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1];",
  "# the fold on other networks: faults in the picture (found in the built page itself, so that each stands there once) and in the fold's words\n"
  "import json\n"
  "_cx = json.load(open(P + 'coxeter.svg.json', encoding='utf-8')); _e = _cx['edges'][0]; _far = next(k for k in range(28) if k not in _e and sorted((_e[0], k)) not in [sorted(x) for x in _cx['edges']])\n"
  "_tx = re.search(r'data-name=\"\\{0, 1\\}\">.*?(<text [^>]*>1</text>)', t).group(1)\n"
  "F += [('a point of the Coxeter picture is put in another class', 'data-cls=\"H\" data-name=\"{0, ∞}\"', 'data-cls=\"O\" data-name=\"{0, ∞}\"'),\n"
  "      ('a joining of the Coxeter picture goes to another point', '<line data-a=\"%d\" data-b=\"%d\" ' % tuple(_e), '<line data-a=\"%d\" data-b=\"%d\" ' % (_e[0], _far)),\n"
  "      ('a point of the picture shows the number of another layer', _tx, _tx.replace('>1</text>', '>3</text>')),\n"
  "      ('a point of the picture has lost its words for a reader that cannot see', '<title>the pair {0, ∞}: a centre in layer 2</title>', '<title></title>'),\n"
  "      ('the Coxeter graph is given 26 points', 'the Coxeter graph: 28 points, each joined to three others. Lay', 'the Coxeter graph: 26 points, each joined to three others. Lay'),\n"
  "      ('the fold says twelve networks', 'thirteen networks of the list can be filled', 'twelve networks of the list can be filled'),\n"
  "      ('the smallest from a group is said to have 168 points', 'have 336 points, and their group’s steps do not commute', 'have 168 points, and their group’s steps do not commute'),\n"
  "      ('four layers are said to be fillable', 'With four layers no network with three joinings at each point can be filled at all.', 'With four layers some networks with three joinings at each point can be filled.'),\n"
  "      ('the referee is said to have checked the census itself', 'It did not check the census itself.', 'It checked the census itself.')]\n"
  "wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1];"),
])

# ---- the figures
patch('make-numbers.py', [
 ("N['DATE'] = '12 and 13 December 2026'\n",
  "N['DATE'] = '12 and 13 December 2026'\n"
  "# the fold on other networks\n"
  "p7 = open(D + 'groups/pgl7.out', encoding='utf-8').read()\n"
  "m1 = re.search(r'\\(1\\) the graph of harmonic pairs: (\\d+) vertices, degrees \\[3\\], girth 7; class sizes A, B, H, O: \\[6, 6, 4, 12\\]; C x P_3: (\\d+) vertices, (\\d+) code vertices; vertices without exactly one code vertex in their closed neighbourhood: 0', p7); assert m1\n"
  "N['COXV'] = m1.group(1); N['COXALL'] = m1.group(2); N['COXCODE'] = m1.group(3)\n"
  "m2 = re.search(r'\\(2\\) PGL\\(2,7\\): (\\d+) maps; s of order 2, u of order 8; s, u generate it: yes; .*X x P_3: (\\d+) vertices, (\\d+) code vertices; vertices without exactly one code vertex in their closed neighbourhood: 0', p7); assert m2; N['CAYV'] = m2.group(1)\n"
  "cg = open(D + 'groups/census-gac-490.out', encoding='utf-8').read().rstrip('\\n').split('\\n')[-1]\n"
  "m3 = re.match(r'orders that are multiples of 14, from 14 to (\\d+): graphs (\\d+) \\(Cayley \\d+\\); with a perfect code of X x P_3: (\\d+) \\(of them Cayley graphs: (\\d+)\\)', cg); assert m3 and m3.group(3) == '13' and m3.group(4) == '3'          # the page says thirteen; the write-up three\n"
  "N['CENSUSTO'] = m3.group(1); hits = re.findall(r'HIT: CVT\\[(\\d+),(\\d+)\\], (NOT a Cayley graph|a Cayley graph)', open(D + 'groups/census-gac-490.out', encoding='utf-8').read())\n"
  "assert len(hits) == 13 and min(int(h[0]) for h in hits) == int(N['COXV']) and min(int(h[0]) for h in hits if h[2] == 'a Cayley graph') == int(N['CAYV'])          # the smallest is the Coxeter graph; the smallest from a group have as many points as the group of pgl7.py\n"
  "tc = open(D + 'groups/thirteen-check.out', encoding='utf-8').read(); assert 'all thirteen pass: yes' in tc and tc.count(', covers the Coxeter graph') == 12 and tc.count('does not cover the Coxeter graph') == 1\n"
  "assert 'census graphs matched: [234, 267, 291] of 234, 267, 291' in open(D + 'groups/cayley336.out', encoding='utf-8').read() and open(D + 'paper/tree4.out', encoding='utf-8').read().count(': yes') == 3\n"
  "r3 = open(D + 'paper/reader/paper-referee-third-report.md', encoding='utf-8').read(); assert 'exactly 13 have a perfect code of X□P_3 | 13, listed below | three programs' in r3 and 'Not checked: the census itself' in r3\n"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("LIST += ['beams/' + x for x in BEAMS] + ['page/' + x for x in PAGE] + ['three-layers.html', 'page-words.txt', 'numbers.json', 'make-numbers.py', 'finish.sh']\n",
  "PAGE += ['coxeter-picture.py', 'coxeter-layout.py', 'coxeter-layout.json', 'coxeter.svg.json', 'patch-coxeter.py']\n"
  "LIST += ['beams/' + x for x in BEAMS] + ['page/' + x for x in PAGE] + ['three-layers.html', 'page-words.txt', 'numbers.json', 'make-numbers.py', 'finish.sh', 'finish-tail.sh']\n"
  "# added later on 13 December 2026: sections 14 and 15 of the note, the short paper with its referee's three looks, the programs on groups, the census and boxes\n"
  "PAPER = ['crosses.tex', 'crosses-v2.tex', 'crosses-v3.tex', 'patch-v3.py', 'patch-v4.py', 'tree.py', 'tree.out', 'tree4.py', 'tree4.out', 'remarks.py', 'remarks.out',\n"
  "         'reader/brief-paper-referee.md', 'reader/paper-referee-report.md', 'reader/crosses-as-sent-to-the-referee.tex',\n"
  "         'reader/brief-paper-referee-second.md', 'reader/paper-referee-second-report.md', 'reader/crosses-as-sent-for-the-second-look.tex',\n"
  "         'reader/brief-paper-referee-third.md', 'reader/paper-referee-third-report.md', 'reader/crosses-as-sent-for-the-third-look.tex']\n"
  "GROUPS = ['search-in-print-groups.md', 'cover.py', 'cover.out', 'cover.json', 'check2184.py', 'check2184.out', 'which-group.py', 'which-group.out', 'pgl.py', 'pgl.out', 'small.py', 'small-7.out', 'small-8.out', 'hit336.py', 'hit336.out',\n"
  "          'census-read.py', 'census-search.py', 'census-search-336.out', 'census-search-490.out', 'census-gac.py', 'census-gac-490.out', 'census-gac-490.times', 'coxeter.py', 'coxeter.out', 'coxeter-pairs.py', 'coxeter-pairs.out',\n"
  "          'coxeter-hand.py', 'coxeter-hand.out', 'pgl7.py', 'pgl7.out', 'cayley336.py', 'cayley336.out', 'covers.py', 'covers.out', 'covers2.py', 'covers2.out', 'thirteen.py', 'thirteen.json', 'thirteen-check.py', 'thirteen-check.out',\n"
  "          'paper-pair.py', 'paper-pair.out']\n"
  "BOXES = ['boxes3.py', 'boxes3.out', 'singular555.py', 'singular555.out']\n"
  "LIST += ['stops.src.md', 'stops-standing.txt'] + ['paper/' + x for x in PAPER] + ['groups/' + x for x in GROUPS] + ['boxes/' + x for x in BOXES]\n"),
 ("PICTURES = ['three-layers.png']\n", "PICTURES = ['three-layers.png', 'paper/crosses.pdf']\n"),
 ("         'reader/plain-reader-report.md': 'CROSSES-PLAIN-READER-REPLY', 'reader/plain-reader-second-report.md': 'CROSSES-PLAIN-READER-SECOND'}\n",
  "         'reader/plain-reader-report.md': 'CROSSES-PLAIN-READER-REPLY', 'reader/plain-reader-second-report.md': 'CROSSES-PLAIN-READER-SECOND',\n"
  "         'paper/reader/paper-referee-report.md': 'CROSSES-PAPER-REFEREE-REPLY', 'paper/reader/paper-referee-second-report.md': 'CROSSES-PAPER-REFEREE-SECOND', 'paper/reader/paper-referee-third-report.md': 'CROSSES-PAPER-REFEREE-THIRD'}\n"),
 ("assert mt('note.md') >= max(mt(f) for f in ['note.src.md', 'extension.src.md', 'standing.txt', 'checker.txt', 'last.txt', 'make-note.py'] + [p + '.out' for p in PROGS]), 'the note is older than a part of it'\n",
  "assert mt('note.md') >= max(mt(f) for f in ['note.src.md', 'extension.src.md', 'standing.txt', 'checker.txt', 'last.txt', 'make-note.py', 'stops.src.md', 'stops-standing.txt'] + [p + '.out' for p in PROGS] + ['paper/' + x for x in PAPER if x.endswith('.out')] + ['groups/' + x for x in GROUPS if x.endswith('.out')] + ['boxes/' + x for x in BOXES if x.endswith('.out')]), 'the note is older than a part of it'\n"
  "for x in [('paper/' + x) for x in PAPER if x.endswith('.out')] + [('groups/' + x) for x in GROUPS if x.endswith('.out') and not x.startswith(('small-', 'census-'))] + [('boxes/' + x) for x in BOXES if x.endswith('.out')]:\n"
  "    assert mt(x) >= mt(x[:-4] + '.py'), 'a print-out older than its program: ' + x\n"
  "assert mt('paper/crosses.pdf') >= mt('paper/crosses.tex') and mt('page/coxeter.svg.json') >= max(mt('page/coxeter-picture.py'), mt('page/coxeter-layout.json')), 'the paper or the picture is older than its source'\n"),
 ("    if f in ('note.md', 'search-in-print.md', 'three-layers.html', 'page-words.txt', 'beams/beams.src.md') or f == 'page/points.html':",
  "    if f in ('note.md', 'search-in-print.md', 'three-layers.html', 'page-words.txt', 'beams/beams.src.md', 'stops-standing.txt', 'paper/crosses.tex', 'groups/search-in-print-groups.md') or f == 'page/points.html':"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
