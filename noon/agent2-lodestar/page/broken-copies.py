"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../lodestar.html; with "draft" ../lodestar-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the pictures and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/lodestar/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('lodestar-draft.html' if draft else 'lodestar.html'), encoding='utf-8').read(); T = '/home/agent2/lodestar-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
F = [('a number of the rule is changed', '"rule":[-180,-210,-90,30,180,210,90,-30]', '"rule":[-180,-200,-90,30,180,210,90,-30]'),
     ('two positions have each other\'s names', '"names":["north","north-east","east"', '"names":["north","east","north-east"'),
     ('the picture\'s scale is another', 'sc: 0.34, arm: 150', 'sc: 0.3, arm: 150'),
     ('the Guard is drawn below when it stands above', 'Math.sin(a), s[1] - DIAL.arm * Math.cos(a)', 'Math.sin(a), s[1] + DIAL.arm * Math.cos(a)'),
     ('the sky turns the wrong way', 'k = (k + 7) % 8; dial();', 'k = (k + 1) % 8; dial();'),
     ('the mistake has the wrong sign', 'function miles(r, s) { return whole(s) - r; }', 'function miles(r, s) { return r - whole(s); }'),
     ('north is called south', "(e > 0 ? 'north' : 'south')", "(e > 0 ? 'south' : 'north')"),
     ('add and take off change places', "(r < 0 ? 'add ' + dm(r) + ' to' : 'take ' + dm(r) + ' off')", "(r < 0 ? 'take ' + dm(r) + ' off' : 'add ' + dm(r) + ' to')"),
     ('a year\'s button leaves the year as it was', "b.addEventListener('click', () => { year = y; dial(); });", "b.addEventListener('click', () => { year = 1574; dial(); });"),
     ('a position\'s button chooses its neighbour', "b.addEventListener('click', () => { k = i; dial(); });", "b.addEventListener('click', () => { k = (i + 1) % 8; dial(); });"),
     ('the rule\'s line is drawn on the wrong side of the pole', 'ry = G.cy - G.sc * r;', 'ry = G.cy + G.sc * r;'),
     ('the star\'s height and its place sideways change places', 'const s = LODE.xy(p[1], p[0])', 'const s = LODE.xy(p[0], p[1])'),
     ('a doubted figure\'s dot stands where the text has it, off the chart', "cy: LODE.cy(b.shown).toFixed(1), r: 4, class: 'dot'", "cy: LODE.cy(b.minutes).toFixed(1), r: 4, class: 'dot'"),
     ('the chart begins ten years early', 'xa: 1560, xb: 1700', 'xa: 1550, xb: 1700'),
     ('the sky\'s line is five minutes high', "LODE.cy(DATA.dist[String(y)]).toFixed(1));", "LODE.cy(DATA.dist[String(y)] + 5).toFixed(1));"),
     ('the arrow skips a book', "$('next').addEventListener('click', () => choose(book + 1));", "$('next').addEventListener('click', () => choose(book + 2));"),
     ('a tap never finds the nearest dot', 'if (d < bd) { bd = d; best = i; }', 'if (d > bd) { bd = d; best = i; }'),
     ('a book\'s figure is changed in the page\'s data', '"minutes":249,"shown":249', '"minutes":249,"shown":239'),
     ('too much is called too little', "(d > 0 ? ' too much' : ' too little')", "(d > 0 ? ' too little' : ' too much')"),
     ('the sentence about the year hedges', "' sea miles out. The worst of the eight is the '", "' sea miles out, or so. The worst of the eight is the '"),
     ('the line under the years names the least mistake as the worst', 'if (m(k) > m(w)) w = k;', 'if (m(k) < m(w)) w = k;'),
     ('the year of the large numbers is misprinted above the folds', 'by a mark the Spanish books give): tap 1470 above', 'by a mark the Spanish books give): tap 1472 above'),
     ('the span of years no longer says whose reading it stands on', ' by my reading of the north-east and south-west (from ', ' (from '),
     ('the pole\'s name stands on the right of the cross whatever line passes there', 'const pb = places.find(clear) || places[2];', 'const pb = places[0];'),
     ('the rule\'s line runs along the line to the Guard where the Guard is level', 'const lvl = k === 2 || k === 6, away', 'const lvl = false, away'),
     ('a position between is said as flatly as a mark of the books', "(k % 2 ? ', as I read this position' : '')", "(k % 2 ? '' : '')"),
     ('the paragraph says again that the east fits no year', 'The rule’s east and west cannot both be right in one year:', 'Its number for the east fits no year:'),
     ('the turn is said to be three hours exactly', '<span>about three hours at a time</span>', '<span>three hours at a time</span>'),
     ('my figure beside Wright\'s is changed', 'By my reckoning it was 38.', 'By my reckoning it was 39.'),
     ('the title claims an answer', '<h1>Did the books keep up with the Pole Star?</h1>', '<h1>The books did not keep up with the Pole Star</h1>'),
     ('the line under the title says a person reviewed the page', 'no person has reviewed this page.', 'a person has reviewed this page.'),
     ('a cell of the folded table of positions is changed', '<td>0° 58′ under</td>', '<td>0° 48′ under</td>'),
     ('the buttons are low to tap', 'min-height:2.75rem;min-width:2.75rem;cursor:pointer}', 'min-height:1.5rem;min-width:2.75rem;cursor:pointer}'),
     ('the page is too wide for a phone', '.room{min-height:6.9rem}', '.room{min-height:6.9rem;min-width:30rem}'),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('the note calls the whole picture to scale', 'The star’s round is to scale; the Guard is drawn the way the line from the star to it lies, but much nearer than it stands.', 'The picture is to scale.'),
     ('the note no longer says that the four figures hang on my reading', ', and their figures hang on it:', ':'),
     ('Wright\'s words are changed', 'when indeede it is almost 40 minutes lesse', 'when indeede it is almost 50 minutes lesse'),
     ('the page opens on the north-east, which is my reading, not on a mark of the books', 'let year = 1574, k = 0, book = -1;', 'let year = 1574, k = 1, book = -1;'),
     ('the east of 1574 is the first program\'s, not the books\'', '[-115.188,-141.2]', '[-90.7,-141.2]'),
     ('the north-east of 1574 is judged where the line leaves the star, the way that was wrong for the east', '[-178.86,', '[-175.046,'),
     ('the sentence for a doubted figure says surely again', "; I think ' + dm(b.shown) + ' was meant, which is drawn; the sky of '", ", surely a slip for ' + dm(b.shown) + ', which is drawn; the sky of '"),
     ('the key no longer says what the gap is', 'The gap between the line and the star is the pilot’s mistake. ', ''),
     ('the paragraph under the chart says three and a half degrees of all six', 'books from which I took a figure have 3° 29′ or more', 'books from which I took a figure have 3° 30′ or more'),
     ('the fold says all six guesses would have held', 'Done as the books say, five of the six would have held.', 'Done as the books say, six of the six would have held.'),
     ('a doubted row has lost its mark', '<td>9° 33′ *</td>', '<td>9° 33′</td>'),
     ('the fold gives the dating as mine', 'I do not call any of this new: neither the table of books nor the dating of the rule.', 'The dating of the rule is new.')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-lodestar.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0; allowed = 1 if draft else 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > allowed; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED') and 'no mark of an unwritten part' not in l), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == allowed; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
