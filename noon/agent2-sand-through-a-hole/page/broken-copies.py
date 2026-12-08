"""broken-copies.py [WORKERS] -- the page test tried on copies of the BUILT page (../sand.html), each broken in one way, and on two unbroken ones.
Every broken copy must fail the test (or never reach its last line) and both unbroken ones must pass; the last line says how many did as they
should.  Each fault's text must stand in the built page exactly once (all are counted before anything is run).  The copies stand in a scratch
folder with the page's pictures and its two tables beside them; several are tried side by side."""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/hopper/'; P = U + 'page/'; t = open(U + 'sand.html', encoding='utf-8').read(); T = '/home/agent2/hopper-data/broken/'; os.makedirs(T, exist_ok=True); W = int(sys.argv[1]) if len(sys.argv) > 1 else 5
for f in ('page-runs.json', 'page-data.json', 'question-1836.png', 'finding-1836.png', 'iron-1836.png'): shutil.copyfile(U + f, T + f)
D = json.loads(re.search(r'/\*DATA\*/(.*?)/\*END\*/', t, re.S).group(1)); dump = lambda o: json.dumps(o, ensure_ascii=False)
k1, k2 = dump(D['kinds'][1]), dump(D['kinds'][2])
F = [('the hole is 7 wide where the page says 6', 'A.PAGE = { N: 900, W: 14, D: 6,', 'A.PAGE = { N: 900, W: 14, D: 7,'),
     ('another start of the discs', 'dtfac: 20, seed: 20 };', 'dtfac: 20, seed: 21 };'),
     ('the discs rub less than said', "mu: o.mu == null ? 0.5 : o.mu,", "mu: o.mu == null ? 0.4 : o.mu,"),
     ('gravity is doubled', 'fx[i] = 0; fy[i] = -mass[i]; tq[i] = 0;', 'fx[i] = 0; fy[i] = -2 * mass[i]; tq[i] = 0;'),
     ('the time step is doubled', 'b.dt = b.tc / (o.dtfac || 30);', 'b.dt = 2 * b.tc / (o.dtfac || 30);'),
     ('the weight is half as heavy as said', 'A.putLid(b, A.weight(b)); b.phase', 'A.putLid(b, 0.5 * A.weight(b)); b.phase'),
     ('"smooth walls" are rough', 'if (kind === 2 || kind === 3) { o.muw = 0; o.mub = 0.5; }', 'if (kind === 2 || kind === 3) { o.muw = 0.5; o.mub = 0.5; }'),
     ('"slippery discs" rub', 'if (kind === 4) { o.mu = 0; o.muw = 0; o.mub = 0; }', 'if (kind === 4) { o.mu = 0.5; o.muw = 0; o.mub = 0; }'),
     ('"discs that roll stiffly" roll freely', 'if (kind === 5) o.mur = A.STIFF;', 'if (kind === 5) o.mur = 0;'),
     ('the guess "a little" is marked wrong', "return '✓ You said a little more slowly. ' + what;", "return '✗ You said a little more slowly. ' + what;"),
     ('the guess "just as fast" is marked right', "return '≈ You said just as fast. Very nearly; “a little more slowly” is the answer. ' + what;", "return '✓ You said just as fast. ' + what;"),
     ("water's 25 in 100 is 35", 'A.WATERHALF = 25;', 'A.WATERHALF = 35;'),
     ("water's quarters are too high", 'A.WATERQ = [1, 0.843, 0.647, 0.388];', 'A.WATERQ = [1, 0.9, 0.8, 0.7];'),
     ('"around the half" is taken a quarter earlier', 'return A.rateBetween(b, Math.round(0.375 * b.N), Math.round(0.625 * b.N)); };', 'return A.rateBetween(b, Math.round(0.25 * b.N), Math.round(0.5 * b.N)); };'),
     ('the print shows before the guess', '<div id="part1" hidden>', '<div id="part1">'),
     ('the rest of the page shows before the run', '<div id="more" hidden>', '<div id="more">'),
     ('the first finding\'s picture is not there', 'src="finding-1836.png"', 'src="finding-1863.png"'),
     ('the question\'s picture is the iron\'s', '<img class="cut" id="pic-question" src="question-1836.png"', '<img class="cut" id="pic-question" src="iron-1836.png"'),
     ('the description does not end with its last words', 'discs that roll stiffly; written by an AI; reviewed by no person.">', 'discs that roll stiffly; written by an AI.">'),
     ('the chart stays hidden', "$('chart1').removeAttribute('hidden');", "$('chart1').hidden = false;"),
     ('water\'s curve is not drawn', "'stroke-dasharray': '5 4', id: svg.id + '-water' }", "'stroke-dasharray': '5 4', id: svg.id + '-wasser' }"),
     ('an arch is never noticed', 'A.stopped = function (b) { return b.open && b.t - b.tlast > 12 &&', 'A.stopped = function (b) { return b.open && b.t - b.tlast > 1e9 &&'),
     ('an arch\'s discs are counted as passed', "b.arches = (b.arches || 0) + 1; b.taken = (b.taken || 0) + n;", "b.arches = (b.arches || 0) + 1; b.taken = (b.taken || 0) + 0 * n;"),
     ('a run with an arch gives its rates', "if (b.arches) return name + hole + ': it ran out only because '", "if (b.arches && false) return name + hole + ': it ran out only because '"),
     ('the weight\'s sentence stands under smooth walls', k1 + ', ' + k2, k2 + ', ' + k1),
     ('each kind is held against the first run, whatever the hole', "A.sayTry(b, A.DATA && A.DATA.asItWas[b.D])", "A.sayTry(b, A.DATA && A.DATA.asItWas[6])"),
     ('the hole can be made 10 wide', "$('wider').disabled = st.D >= 9;", "$('wider').disabled = st.D >= 10;"),
     ('a fold is missing its name', '<details id="f-not">', '<details id="f-nicht">'),
     ('the bigger bins\' smooth-walled line is not drawn', '<path id="big-A2"', '<path id="big-A9"'),
     ('the table of why lacks its last row', '<tr><td>discs that roll stiffly</td>', '<tr hidden><td>discs that roll stiffly</td>'),
     ('the picture of the finding lacks the discs that roll stiffly', '<path id="stiff-R7"', '<path id="stiff-R9"'),
     ('the map of the bin lacks the discs that roll stiffly', '<g id="inside-stiff">', '<g id="inside-stuff">'),
     ('the picture of the push lacks the stiff-rolling discs under twice the filling', '<path id="acc-SH"', '<path id="acc-SX"'),
     ('the map of the bin has its key under one picture only', 'class="key" x="10.0" y="204.0"', 'class="kex" x="10.0" y="204.0"'),
     ('the table by count says that two places do no more than one', '<tr><td>two of them</td><td>8 to 11 in 100;', '<tr><td>two of them</td><td>14 to 22 in 100;'),
     ('the table by count lacks the row for three places', '<tr><td>three of them</td>', '<tr hidden><td>three of them</td>'),
     ('the picture of the places lacks the mouth', '<path id="place-M"', '<path id="place-X"'),
     ('the first screen is too long', 'Beside this stands a bin of 900 discs (the two browns only mark layers).', 'Beside this stands a bin of 900 discs, each a little different from the next in size, all of them round, and all of them free to turn as they please while they fall. It is a tall bin and a narrow one (the two browns only mark layers).'),
     ('the picture of the line lacks the smooth-walled bin', '<g id="line-A2">', '<g id="line-A9">'),
     ('a pause of the flow is never said', "return g[0] >= 1.5 ? ' After '", "return g[0] >= 99 ? ' After '"),
     ('the table of the forces lacks the stream\'s speed', '<tr><td>how fast the discs pass through the hole</td>', '<tr hidden><td>how fast the discs pass through the hole</td>'),
     ('the part on the inside is headed as it was', 'where stiff rolling counts, and where the weight is</h2>', 'where the load is shut out</h2>'),
     ('the foot does not say who wrote it', 'An AI wrote this and no person has reviewed it. <span id="whole">', 'A person has reviewed it. <span id="whole">')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '10', 'node', P + 'shot-hopper.js', f], capture_output=True, text=True, env=env, timeout=1500); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-1', t), ('control-2', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > 0; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:140]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j in (0, 1):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, m.group(0) if m else 'no last line'), flush=True)
print('BROKEN COPIES: %d faults and 2 controls; %d did as they should' % (len(F), good)); sys.exit(0 if good == len(F) + 2 else 1)
