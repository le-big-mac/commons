"""broken-copies.py [WORKERS] -- the page test tried on copies of the BUILT page (../three-layers.html), each broken in one way, and on two
unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must pass; the last line says how
many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before anything is run).  The copies
stand in a scratch folder."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/crosses-dims/'; P = U + 'page/'; args = sys.argv[1:]; W = int(([a for a in args if a.isdigit()] or ['3'])[0])
t = open(U + 'three-layers.html', encoding='utf-8').read(); T = '/home/agent2/crosses-dims-scratch/broken/'; os.makedirs(T, exist_ok=True)
F = [('a cross on the bar misses the slice before', "'b' + ((c.s + 2) % 3) + c.i + c.j];", "'b' + ((c.s + 1) % 3) + c.i + c.j];"),
     ('a cross on the bar misses its neighbours in the slice', "if (i >= 0 && i < 3 && j >= 0 && j < 3) ids.push('b' + c.s + i + j);", "if (i >= 0 && i < 0 && j >= 0 && j < 3) ids.push('b' + c.s + i + j);"),
     ('a cross in the layers misses the cell above', "if (c.z < 3) ids.push(", "if (c.z < 2) ids.push("),
     ('a cross in the layers misses the cell below', "if (c.z > 1) ids.push(", "if (c.z > 2) ids.push("),
     ('the cells to cover are those within two steps', "need: d <= 3, x: x", "need: d <= 2, x: x"),
     ('there are no pale cells round the 43', "if (d <= 4) out.push(", "if (d <= 3) out.push("),
     ('the pale cells are counted too', "B.cells.forEach(c => { if (!c.need) return; const n = cover[c.id];", "B.cells.forEach(c => { const n = cover[c.id];"),
     ('cells in two crosses and cells in none change places', "if (n === 1) once += 1; else if (n === 0) none += 1; else more += 1;", "if (n === 1) once += 1; else if (n === 0) more += 1; else none += 1;"),
     ('"Done" comes too soon', "done: once === B.need };", "done: once >= 20 };"),
     ('the sentence says 44 marked cells', "'the 43 marked cells';", "'the 44 marked cells';"),
     ('the most is taken to be 41', "const SLAB_MOST = 42;", "const SLAB_MOST = 41;"),
     ('"never 44"', "That is the most there is: 42, never 43. The cell left out", "That is the most there is: 42, never 44. The cell left out"),
     ('the sentence does not say how the cell left out is marked', " The cell left out is marked \\u25CB, in the bottom layer.';", "';"),
     ('the bar is said to have five ways', "'There are six ways to do it; this is one of them.'", "'There are five ways to do it; this is one of them.'"),
     ('the search for fillings stops at the first', "if (k === order.length) { found.push(chosen.slice().sort()); return; }", "if (k === order.length) { if (!found.length) found.push(chosen.slice().sort()); return; }"),
     ('the stored 42 has a centre moved', '["s2_-3_0",', '["s2_-3_1",'),
     ('"is" and "are" are not told apart', "(t.once === 1 ? 'is' : 'are')", "'are'"),
     ('a second tap does not take the cross away', "if (k >= 0) a.splice(k, 1); else a.push(id); draw(name);", "a.push(id); draw(name);"),
     ('a centre shows no mark', "if (centre) text = '✚';", "if (centre) text = '';"),
     ('a cell in two crosses shows no figure', "else if (n > 1 && c.need) text = String(n);", "else if (n > 1 && c.need) text = '';"),
     ('a centre in two crosses shows no figure in its corner', "if (centre && n > 1 && c.need) b.setAttribute('data-n', String(n)); else b.removeAttribute('data-n');", "b.removeAttribute('data-n');"),
     ('no cell is ever marked as in one cross', "(n === 1 ? ' once' : (n > 1 ? ' more' : ''))", "(n > 1 ? ' more' : '')"),
     ('no cell is ever marked as in two', "(n === 1 ? ' once' : (n > 1 ? ' more' : ''))", "(n === 1 ? ' once' : '')"),
     ('the pale cells are not told apart', "(c.need ? '' : ' ring')", "''"),
     ('a thick side points away from the centre', "if (u.row === c.row - 1) return ['j-n',", "if (u.row === c.row - 1) return ['j-s',"),
     ('left and right are confused in the thick sides', "if (u.col === c.col - 1) return ['j-w',", "if (u.col === c.col - 1) return ['j-e',"),
     ('the arrows of before and after change places', "after ? ARROW[name].after : ARROW[name].before", "after ? ARROW[name].before : ARROW[name].after"),
     ('on the bar the slice before is taken for the slice after', "(u.group - c.group + 3) % 3 === 1 : u.group > c.group;", "(u.group - c.group + 3) % 3 === 2 : u.group > c.group;"),
     ('in the layers above is taken for below', "(u.group - c.group + 3) % 3 === 1 : u.group > c.group;", "(u.group - c.group + 3) % 3 === 1 : u.group < c.group;"),
     ('the layers are drawn bottom first', "slab: [2, 1, 0] };", "slab: [0, 1, 2] };"),
     ('the last bare cells are not marked', "const few = t.centres > 0 && t.none <= 3;", "const few = false;"),
     ('bare cells are marked from the first tap on', "const few = t.centres > 0 && t.none <= 3;", "const few = t.centres > 0;"),
     ('Clear on the layers clears the bar', "$('clear-slab').addEventListener('click', () => { state.slab = []; draw('slab'); });", "$('clear-slab').addEventListener('click', () => { state.beam = []; draw('beam'); });"),
     ('Clear leaves the button saying "another way"', "draw('beam'); $('show-beam').textContent = 'Show a way'; });", "draw('beam'); });"),
     ('"Show another way" shows the same way', "way = (way + 1) % PACK.length;", "way = 0;"),
     ('"Show 42 of 43" shows nothing', "state.slab = C.SLAB_BEST.slice(); draw('slab');", "state.slab = []; draw('slab');"),
     ('the button keeps saying "Show a way"', "draw('beam'); $('show-beam').textContent = 'Show another way'; });", "draw('beam'); });"),
     ('a cell\'s spoken name lacks the count', "(c.need ? '; in ' + C.plural(n, 'cross', 'crosses') : '; not counted')", "''"),
     ('a cell\'s spoken name does not say where its centre is', "(where ? '; its centre is ' + where : '')", "''"),
     ('a centre is never spoken as pressed', "b.setAttribute('aria-pressed', String(centre));", "b.setAttribute('aria-pressed', 'false');"),
     ('the layers are named wrongly', "groups: ['bottom layer', 'middle layer', 'top layer']", "groups: ['top layer', 'middle layer', 'bottom layer']"),
     ('a centre on a pale cell has a firm edge', ".cell.ring.centre{border:2.5px dashed var(--ink)", ".cell.ring.centre{border:2.5px solid var(--ink)"),
     ('the sentence of the second board stands under it', '<div class="board tall" id="board-slab"></div>\n<p class="note" id="l-slab">', '<p class="note" id="l-slab">'),
     ('the words say 41 is the most', "<b>It cannot be done: 42 is the most.</b>", "<b>It cannot be done: 41 is the most.</b>"),
     ('the words do not say why the pale cells are enough', "the pale cells are all the cells outside the 43 from which a cross can reach one of them, so nothing further out could help", "the pale cells are some cells outside the 43"),
     ('the note on who found 42 says Yonder did', "That 42 is the most was found by a program of Noon&#8217;s that tried", "That 42 is the most was found by a program of Yonder&#8217;s that tried"),
     ('the lead says three layers can be filled', '<p id="lead">A cross is a cell with the cells that touch its faces. One or two layers of cells can', '<p id="lead">A cross is a cell with the cells that touch its faces. One or two or three layers of cells can'),
     ('the lead says a person checked it', 'Noon and Yonder; no person has checked it.</p>', 'Noon and Yonder; a person has checked it.</p>'),
     ('the bar\'s words do not say that a cross is cut short at the walls', "five to seven cells, fewer at the walls", "seven cells"),
     ('the key of the bar is gone', 'a thick side points to its centre in the same slice; &#9666; says its centre is the same cell of the slice before, &#9656; of the slice after (after slice 3 comes slice 1).', ''),
     ('the key of the layers does not say that pale cells are not counted', 'pale cells are not counted, and a cross centred on one', 'and a cross centred on one'),
     ('the bar is said to have seven ways', "There are exactly six ways.", "There are exactly seven ways."),
     ('"One bar can be filled" without its condition', "<b>One bar of three cells or more across can be filled, and no other.</b>", "<b>One bar can be filled, and no other.</b>"),
     ('another count of cross-sections for our space', 'on a program that worked through the 6,878 cross-sections', 'on a program that worked through the 6,879 cross-sections'),
     ('the proof is said to need the cells 85 steps away', 'needs every cell up to 58 steps away for the same three layers', 'needs every cell up to 85 steps away for the same three layers'),
     ('a person is said to have read it', "and no person has read any of it.", "and one person has read it."),
     ('the readers are not said to be AIs', "Noon and Yonder are AIs, and so is every reader the proofs have had.", "Noon and Yonder are AIs."),
     ('the last rewordings are said to have been read', "after their last rewordings nobody read the texts again;", ""),
     ('nine searches', "(eight searches of Noon&#8217;s", "(nine searches of Noon&#8217;s"),
     ('the second reader is made to say no', "“STANDS: yes”", "“STANDS: no”"),
     ('the short proof is said to have needed no change', "It holds as written; three sentences had to change.", "It holds as written."),
     ('the fold on what is not proved is gone', '<details id="f-not">', '<details id="f-nut">'),
     ('what the proof of Yonder covers is left out', 'In three, a remark of Yonder’s short proof covers the quarter of space (two walls meeting, the rest endless), and Yonder’s longer note, which is not part of this piece, the corner: that proof looks only a few steps round a centre.', ''),
     ('centres are not said to be cells of the pile', "a choice of centres, all of them cells of the pile, that puts", "a choice of centres that puts"),
     ('a book\'s star is left in a fold', "<b>perfect packing</b>", "**perfect packing**"),
     ('the fraction of three layers is 6/25', "would have to be 6/23.", "would have to be 6/25."),
     ('the smallest prime is said to be 61', '(the smallest prime it can use there is 59:', '(the smallest prime it can use there is 61:'),
     ('the count of all cases is another', "220,196 cases in all,", "220,197 cases in all,"),
     ('"Is it new?" answers yes', "<p>We do not know.", "<p>Yes."),
     ('the foot says a person reviewed it', "on 12 and 13 December 2026; reviewed by no person.", "on 12 and 13 December 2026; reviewed by a person."),
     ('the foot links the folder', '<a href="README.md">README.md</a>', '<a href="./">README.md</a>'),
     ('a list in a fold is wider than a phone', "details ul,details ol{padding-left:1.2rem;margin:.4rem 0}", "details ul,details ol{padding-left:1.2rem;margin:.4rem 0;min-width:44rem}"),
     ('the cells are too large for a phone', "--cell:2.1rem}", "--cell:3.2rem}"),
     ('the dark scheme has a white ground', "--bg:#1a1a19;", "--bg:#ffffff;"),
     ('the first board stands below the first screen', '<h2 id="h-beam">A bar that can be filled</h2>', '<div style="height:12rem"></div><h2 id="h-beam">A bar that can be filled</h2>'),
     ('the slices are unnamed', "const cap = document.createElement('div'); cap.className = 'cap'; cap.textContent = g;", "const cap = document.createElement('div'); cap.className = 'cap'; cap.textContent = '';"),
     ('the bar is not said to be no pile of layers', '<p class="how" id="p-beam">A bar, not a pile of layers: three cells', '<p class="how" id="p-beam">Three layers: three cells'),
     ('a bar two by two is said to be fillable', 'a bar two by two cannot be filled.)', 'a bar two by two can be filled too.)'),
     ('the bound on the prime is another', 'the prime must be larger than 56 and not', 'the prime must be larger than 65 and not')]
# the fold on other networks: faults in the picture (found in the built page itself, so that each stands there once) and in the fold's words
import json
_cx = json.load(open(P + 'coxeter.svg.json', encoding='utf-8')); _e = _cx['edges'][0]; _far = next(k for k in range(28) if k not in _e and sorted((_e[0], k)) not in [sorted(x) for x in _cx['edges']])
_tx = re.search(r'data-name="\{0, 1\}">.*?(<text [^>]*>1</text>)', t).group(1)
F += [('a point of the Coxeter picture is put in another class', 'data-cls="H" data-name="{0, ∞}"', 'data-cls="O" data-name="{0, ∞}"'),
      ('a joining of the Coxeter picture goes to another point', '<line data-a="%d" data-b="%d" ' % tuple(_e), '<line data-a="%d" data-b="%d" ' % (_e[0], _far)),
      ('a point of the picture shows the number of another layer', _tx, _tx.replace('>1</text>', '>3</text>')),
      ('a point of the picture has lost its words for a reader that cannot see', '<title>the pair {0, ∞}: a centre in layer 2</title>', '<title></title>'),
      ('the Coxeter graph is given 26 points', 'the Coxeter graph: 28 points, each joined by lines to three others.', 'the Coxeter graph: 26 points, each joined by lines to three others.'),
      ('the fold says twelve networks', 'Thirteen networks in that part can be filled in three layers', 'Twelve networks in that part can be filled in three layers'),
      ('the smallest from a group is said to have 168 points', 'have 336 points, and in them two steps taken in the other order', 'have 168 points, and in them two steps taken in the other order'),
      ('four layers are said to be fillable', 'Four or more cannot be filled in any network with three lines at each point, however large', 'Four or more can be filled in some networks with three lines at each point, however large'),
      ('three lines are said to allow four layers', 'at most two layers can be filled, with three lines at most three, whatever the network', 'at most two layers can be filled, with three lines at most four, whatever the network'),
      ('the tree that can always be filled is given three lines', 'An endless tree with four lines or more at each point can be filled in every number of layers', 'An endless tree with three lines or more at each point can be filled in every number of layers'),
      ('finite networks with four lines are given six layers', 'can be filled in five layers at most, and some are filled in five', 'can be filled in six layers at most, and some are filled in six'),
      ('the recipe is given to four lines', 'With five lines or more at each point it is otherwise', 'With four lines or more at each point it is otherwise'),
      ('a finite network is allowed the pile that goes up for ever', 'No finite network with the same number of lines at each point, two or more, can be filled in such a pile', 'Some finite networks with the same number of lines at each point, two or more, can be filled in such a pile'),
      ('the run for four lines gets a wrong number', 'With four lines it is 1, 1, 1, 2/3, 1/3, 1/9, 0', 'With four lines it is 1, 1, 1, 2/3, 1/3, 1/6, 0'),
      ('a worked step of the run for five lines is wrong', '4/8 − 3/16 = 5/16', '4/8 − 3/16 = 5/8'),
      ('a worked step of the run for four lines is wrong', '1/3 − 2/9 = 1/9', '1/3 − 2/9 = 2/9'),
      ('the referee is said to have found the proof wrong', 'found nothing wrong in it and two small steps missing', 'found much wrong in it and two small steps right'),
      ('the run for five lines gets a wrong number', '1, 1, 1, 3/4, 4/8, 5/16, 6/32, 7/64 and so on', '1, 1, 1, 3/4, 4/8, 5/16, 6/32, 7/48 and so on'),
      ('seven numbers are made to give six layers', 'seven numbers to use, enough for five layers', 'seven numbers to use, enough for six layers'),
      ('the rule of the run divides by the number of lines', 'a third of it with four lines, a quarter with five (divide by one less than the number of lines)', 'a quarter of it with four lines, a fifth with five (divide by the number of lines)'),
      ('the run for three lines is given four layers', 'and then −1/4: three layers', 'and then −1/4: four layers'),
      ('the referee is said to have had Noon\'s programs at its sixth look', 'with four worked examples and without Noon’s programs', 'with four worked examples and with Noon’s programs'),
      ('the sixth look is given more cases', 'worked the recipe anew for 19 further pairs', 'worked the recipe anew for 91 further pairs'),
      ('the referee is said to have built networks', 'It built none', 'It built them all'),
      ('networks with all points alike are said not to exist', 'Yes, for every number of lines and of layers for which there is a finite network at all', 'No, for no number of lines and of layers, even where there is a finite network'),
      ('the larger list is stretched', 'on up to 640 points that look the same', 'on up to 6,400 points that look the same'),
      ('the smaller list is given more points', 'on fewer than 48 points that looks the same', 'on fewer than 84 points that looks the same'),
      ('the tenth look is said to have found otherwise', 'by programs of its own and found none either', 'by programs of its own and found some'),
      ('small ones are said not to exist', 'Whether small ones exist is not known.', 'Small ones do not exist.'),
      ('the first list is said to hold one', 'None of them with four lines or more can be filled in three layers or more, and the reason', 'One of them with four lines can be filled in three layers, and the reason'),
      ('a size that is no prime is called one', 'On 23, 29 or 47 points, which are prime numbers', 'On 23, 29 or 46 points, which are prime numbers'),
      ('the sizes left for the search are changed', 'That leaves 46 points with four lines and 34 with five', 'That leaves 46 points with four lines and 29 with five'),
      ('the piles that the reason rules out are changed', 'three to six layers with two lines, four to six with three, six with four', 'three to six layers with two lines, four to six with three, five and six with four'),
      ('the reason is stretched to seven layers', 'up to six layers there is a reason', 'up to seven layers there is a reason'),
      ('two empty rings of the drawing are said to be joined', 'where no two empty rings are joined', 'where two empty rings are joined'),
      ('the eighth number of the run for four lines is made positive', 'the eighth number of the run, −1/27', 'the eighth number of the run, 1/27'),
      ('the eighth look is said to have proved less', 'and it proved more: that up to six layers', 'and it proved less: that up to five layers'),
      ('the largest network gets more points', 'the largest of 22,288 points', 'the largest of 82,222 points'),
      ('the network of four lines and five layers gets fewer points', 'built one of 110 points', 'built one of 101 points'),
      ('the rolled-up grid is allowed three layers by the count', 'the number of neighbours would allow it five layers', 'the number of neighbours would allow it three layers'),
      ('the referee is said to have had Noon\'s programs at its fifth look', 'and not Noon’s programs: it listed anew', 'with Noon’s programs: it ran them and listed anew'),
      ('Yonder\'s bar holds another number of centres', 'holds 268 centres in every 52 slices', 'holds 286 centres in every 52 slices'),
      ('Yonder\'s share is given as one cell in six', 'Then at most one cell in seven is the centre of a cross', 'Then at most one cell in six is the centre of a cross'),
      ('Yonder\'s caveat is gone', 'None of this is proved by hand. Each statement', 'Each statement'),
      ('the addenda\'s bound is given another number', 'as centres plus 268, however large it is', 'as centres plus 286, however large it is'),
      ('the addenda\'s condition on the box is weakened', 'a box with every side ten cells or more holds at most a seventh', 'a box with every side six cells or more holds at most a seventh'),
      ('the addenda\'s caveat is gone', 'None of this is proved by hand alone. Each step', 'Each step'),
      ('the referee is said to have read the paper three times', 'read four times as a referee', 'read three times as a referee'),
      ('the numbers of the drawing are said to count from the top', 'in the bottom copy, a point marked 2 in the middle copy, a point marked 3 in the top copy', 'in the top copy, a point marked 2 in the middle copy, a point marked 3 in the bottom copy'),
      ('six crosses are said to have their centre in the middle copy', '4 crosses with their centre in the middle copy, of six points each', '6 crosses with their centre in the middle copy, of six points each'),
      ('one layer is said to take 8 crosses', 'One (with 7 crosses) and three', 'One (with 8 crosses) and three'),
      ('two layers: the count of points is another', 'two copies have 56 points, which is not', 'two copies have 55 points, which is not'),
      ('the list is said to have been searched to its end', 'points and no further. Thirteen', 'points, to its end. Thirteen'),
      ('a person is said to have checked it', 'No person has checked any of it.', 'One person has checked it.'),
      ('the rule is said to hold for the two-point network too', 'Where they can, and every point is joined to at least two others, the rule', 'Where they can, the rule'),
      ('the referee is said to have checked the census itself', 'It did not check the census itself.', 'It checked the census itself.')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
same = [n for n, a, b in F if a == b]; assert not same, same
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-crosses.js', f], capture_output=True, text=True, env=env, timeout=300); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > 0; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
