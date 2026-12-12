"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../two-families.html; with "draft"
../two-families-draft.html), each broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never
reach its last line) and the unbroken ones must pass; the last line says how many did as they should.  Each fault's text must
stand in the built page exactly once (all are counted before anything is run).  The copies stand in a scratch folder."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/chomp4/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['3'])[0])
t = open(U + ('two-families-draft.html' if draft else 'two-families.html'), encoding='utf-8').read(); T = '/home/agent2/chomp4-scratch/broken/'; os.makedirs(T, exist_ok=True)
N = json.load(open(U + 'numbers.json', encoding='utf-8'))['N']
F = [('the sentence calls a width LOW only under 0.18', "family: a < 200 ? null : (med * 100 <= 21 * a ? 'LOW' : 'HIGH')", "family: a < 200 ? null : (med * 100 <= 18 * a ? 'LOW' : 'HIGH')"),
     ('the page\'s count calls a width LOW only under 0.18', "var m = D.med[a] * 100 <= 21 * a, b = D.row.charAt(a) === '2';", "var m = D.med[a] * 100 <= 18 * a, b = D.row.charAt(a) === '2';"),
     ('shares are cut off, not rounded', "var q = Math.floor((2000 * x + a) / (2 * a));", "var q = Math.floor((1000 * x) / a);"),
     ('the bite\'s column is one too low', "return { a: a, row: r, col: t + 1, t: t,", "return { a: a, row: r, col: t, t: t,"),
     ('a row-3 bite is said to leave rows 1 and 3 whole', "'It leaves rows 1 and 2 whole and '", "'It leaves rows 1 and 3 whole and '"),
     ('"the next row-2 width" finds the others', "if ((D.row.charAt(x) === '2') === want) return x;", "if ((D.row.charAt(x) === '2') !== want) return x;"),
     ('the longest fourth row is given as the middle one', "' The longest fourth row among them has ' + num(i.maxd)", "' The longest fourth row among them has ' + num(i.med)"),
     ('the cap is given one square too long', "' No lost position of this width has a fourth row longer than ' + num(i.t)", "' No lost position of this width has a fourth row longer than ' + num(i.col)"),
     ('below 200 columns the page does not say why no family is named', "if (i.family === null) s += ' (The paper sorts", "if (false) s += ' (The paper sorts"),
     ('thousands are set off with points', "replace(/\\B(?=(\\d{3})+(?!\\d))/g, ',')", "replace(/\\B(?=(\\d{3})+(?!\\d))/g, '.')"),
     ('the dots of row 3 are drawn as row 2\'s', "if (D.row.charAt(a) === '2') low += p; else high += p;", "if (D.row.charAt(a) === '3') low += p; else high += p;"),
     ('the dots stand at the longest fourth row, not the middle one', "yOf(D.med[a] / a).toFixed(1) + 'h0'", "yOf(D.maxd[a] / a).toFixed(1) + 'h0'"),
     ('the ring stands beside the chosen width', "r.setAttribute('cx', xOf(a));", "r.setAttribute('cx', xOf(a + 300));"),
     ('a width below 200 is ringed on a chart that has no dot for it', "a = st.a, on = a >= FROM;", "a = st.a, on = true;"),
     ('the bar shows one row too few bitten', "if (k < i.row) svg.appendChild(el('rect', { x: BX0, y: y, width: BX1 - BX0, height: RH, 'class': 'kept' }));", "if (k <= i.row) svg.appendChild(el('rect', { x: BX0, y: y, width: BX1 - BX0, height: RH, 'class': 'kept' }));"),
     ('the bite is drawn as if every bar had 6,000 columns', "var cut = BX0 + (BX1 - BX0) * i.t / i.a;", "var cut = BX0 + (BX1 - BX0) * i.t / D.top;"),
     ('the bar\'s label gives the column before the bite', "'the bite: row ' + i.row + ', column ' + C.num(i.col)", "'the bite: row ' + i.row + ', column ' + C.num(i.t)"),
     ('a tap on the chart is read as if the chart began at nought', "pick(FROM + (x - X0) / (X1 - X0) * (D.top - FROM));", "pick((x - X0) / (X1 - X0) * D.top);"),
     ('a width beyond the count is not brought back', "if (a > D.top) a = D.top; st.a = a; show();", "st.a = a; show();"),
     ('the spread\'s sentence swaps the two kinds', "C.num(S.low[k]) + ' lost positions at widths with the first bite in row 2 and ' + C.num(S.high[k])", "C.num(S.high[k]) + ' lost positions at widths with the first bite in row 2 and ' + C.num(S.low[k])"),
     ('a tap on the spread reads the next bin', "k = Math.floor((x - SX0) / (SX1 - SX0) * 100); st.bin", "k = Math.floor((x - SX0) / (SX1 - SX0) * 100) + 1; st.bin"),
     ('the row-2 curve runs on along the ground to the right edge', "while (last > 0 && arr[last] === 0) last--;", ""),
     ('the page\'s count adds a disagreement', "the two disagree at ' + c.disagree + ' widths.", "the two disagree at ' + (c.disagree + 1) + ' widths."),
     ('the "row-2 bite" button goes to another row', "$('next2').addEventListener('click', function () { var x = C.next(D, st.a, 1, true);", "$('next2').addEventListener('click', function () { var x = C.next(D, st.a, 1, false);"),
     ('the plus button goes two columns up', "$('plus').addEventListener('click', function () { pick(st.a + 1); });", "$('plus').addEventListener('click', function () { pick(st.a + 2); });"),
     ('the back button stays on at the first width', "$('prev2').disabled = C.next(D, st.a, -1, true) === null;", "$('prev2').disabled = false;"),
     ('a band\'s name stands on the wrong side', "{ x: X1 - 2, y: yOf(0.171), 'text-anchor': 'end', 'class': 'serieslab' }, 'first bite in row 2'", "{ x: X1 - 2, y: yOf(0.225), 'text-anchor': 'end', 'class': 'serieslab' }, 'first bite in row 2'"),
     ('the legend\'s colours are swapped', '<div class="legend"><span>first bite in row 2</span><span class="h">first bite in row 3 or 4</span></div>', '<div class="legend"><span class="h">first bite in row 2</span><span>first bite in row 3 or 4</span></div>'),
     ('the chart is pushed off the first screen', '<svg id="dots"', '<p style="height:300px"></p><svg id="dots"'),
     ('the charts are wider than a phone', "svg{display:block;width:100%;", "svg{display:block;width:125%;"),
     ('the foot links to the folder', 'start with <a href="README.md">README.md</a>', 'start with <a href="./">README.md</a>'),
     ('in the dark the row-2 dots keep their light blue', "--one:#3987e5", "--one:#2a78d6"),
     ('a fold has another name', '<details id="f-three">', '<details id="f-three2">'),
     ('a fold stands open', '<details id="f-known">', '<details id="f-known" open>'),
     ('a figure of a paragraph is another', 'is %s where the bar&#8217;s first bite lies in row 2' % N['M3_LOW'], 'is 0.35533 where the bar&#8217;s first bite lies in row 2'),
     ('the table begins at five columns', '"top":6000,"first":4,', '"top":6000,"first":5,'),
     ('tables are set in one line and cannot be pushed sideways', ".tw{overflow-x:auto}.narrow table{", ".tw{overflow-x:visible}td{white-space:nowrap}.narrow table{"),
     ('a print-out\'s lines are cut at the screen\'s edge', "pre{font-size:.72rem;white-space:pre-wrap;overflow-wrap:anywhere;", "pre{font-size:.72rem;white-space:pre;overflow-x:auto;"),
     ('the piece that runs up ends at the wrong height', "'L' + px(1).toFixed(1) + ' ' + py(be).toFixed(1), 'class': 'piece only'", "'L' + px(1).toFixed(1) + ' ' + py(0.5).toFixed(1), 'class': 'piece only'"),
     ('the piece that is missing at row-2 widths is drawn in the colour of every width', "'class': 'piece only', id: 'piece3'", "'class': 'piece', id: 'piece3'"),
     ('the second chart does not say what it counts', "{ x: 2, y: 9, id: 'sytitle' }, 'lost positions in each hundredth of the width'", "{ x: 2, y: 9, id: 'sytitle' }, 'lost positions'"),
     ('the "other" back button goes to row-2 widths', "$('prevother').addEventListener('click', function () { var x = C.next(D, st.a, -1, false);", "$('prevother').addEventListener('click', function () { var x = C.next(D, st.a, -1, true);"),
     ('the "other" back button stays on at the first width', "$('prevother').disabled = C.next(D, st.a, -1, false) === null;", "$('prevother').disabled = false;"),
     ('the other widths are drawn as a line again, not as an area', "'class': 'area', id: 'step-high'", "'class': 'step high', id: 'step-high'"),
     ('two pieces of the drawing carry the same name', "'class': 'serieslab piecelab' }, 'piece 3'", "'class': 'serieslab piecelab' }, 'piece 2'"),
     ('the jump buttons fall off the first screen', ".line.jump{flex-wrap:nowrap;margin-top:0}", ".line.jump{flex-wrap:wrap;margin-top:12rem}"),
     ('the note on six rows is not where the test looks for it', '<p class="note" id="p-more">', '<p class="note" id="p-less">'),
     ('the page does not open on the game', '<p id="lead">Chomp: two players bite at a bar of chocolate.', '<p id="lead">Two players bite at a bar of chocolate.'),
     ('the key of the bar is the wrong way round', '<span class="g">what the first bite leaves</span><span class="b">what it takes</span>', '<span class="g">what it takes</span><span class="b">what the first bite leaves</span>'),
     ('the second chart has no figures up its side', "'class': 'ytick' }, C.num(v)", "'class': 'ytick' }, ''")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
same = [n for n, a, b in F if a == b]; assert not same, same
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-two.js', f], capture_output=True, text=True, env=env, timeout=420); out = r.stdout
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
