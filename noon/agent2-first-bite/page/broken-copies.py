"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../first-bite.html; with "draft"
../first-bite-draft.html), each broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never
reach its last line) and the unbroken ones must pass; the last line says how many did as they should.  Each fault's text must
stand in the built page exactly once (all are counted before anything is run).  The copies stand in a scratch folder with
the test's own copies of core.js and data.js beside them."""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/chomp/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['3'])[0])
t = open(U + ('first-bite-draft.html' if draft else 'first-bite.html'), encoding='utf-8').read(); T = '/home/agent2/chomp-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('page/core.js', 'page/data.js'): shutil.copyfile(U + f, T + f)
D = json.loads(open(P + 'data.js').read().split('var DATA = ', 1)[1].rstrip().rstrip(';'))
five = '"5":{"from":5,"to":%d,"bites":"%s' % (D['rows']['5']['to'], D['rows']['5']['bites'][:24]); assert five.endswith(D['rows']['5']['bites'][:24]) and D['rows']['5']['bites'].startswith('2,2;')
multi6 = json.dumps([6, 13, 'old', '4,12 5,9'], separators=(',', ':')) + ','
F = [('the blocking rule is dropped', "if (val === j) return OVER;", "if (val === -1) return OVER;"),
     ('the smallest free length starts one late', "for (j = c0; j <= B; j++) if (!mask[j]) return j;", "for (j = c0 + 1; j <= B; j++) if (!mask[j]) return j;"),
     ('a bite leaves one square too many', "for (k = i; k < out.length; k++) if (out[k] > j) out[k] = j;", "for (k = i; k < out.length; k++) if (out[k] > j + 1) out[k] = j + 1;"),
     ('the machine never takes a winning bite', "if (best) return { bite: best, winning: true };", "if (best && false) return { bite: best, winning: true };"),
     ('a lost position is called won', "return box.g[r] === pos[0];", "return box.g[r] !== pos[0];"),
     ('a winning first bite is called losing', "(first ? (good ? ': a winning first bite.", "(first ? (!good ? ': a winning first bite."),
     ('the poison can be bitten', "if (i === 0 && j === 0) { say('That is the poisoned square.", "if (i === 9 && j === 0) { say('That is the poisoned square."),
     ('the marked squares are others', "draw({ win: w });", "draw({ win: [[1, 1]] });"),
     ('the count of first bites is one too many', "' out of ' + (st.a * st.b - 1) + ': '", "' out of ' + (st.a * st.b) + ': '"),
     ('bars with more than one are not coloured', "'class': multi ? 'lit multi' : 'lit'", "'class': 'lit'"),
     ('the number above a column is missing', "if (multi) svg.appendChild(el('text', {", "if (multi && false) svg.appendChild(el('text', {"),
     ('the window is narrower', "var lane = { a: 5, start: 5, W: 40, sel: null };", "var lane = { a: 5, start: 5, W: 30, sel: null };"),
     ('the left arrow goes two', "select((lane.sel === null ? lane.start : lane.sel) - 1);", "select((lane.sel === null ? lane.start : lane.sel) - 2);"),
     ('a mouse lights one column too few', "if (on && ii >= i && jj >= j && jj < st.pos[ii]", "if (on && ii >= i && jj > j && jj < st.pos[ii]"),
     ('three bites are read as a pair is', "(names.length === 3 ? names[0] + '; ' + names[1] + '; and ' + names[2] : names.join(' and '))", "names.join(' and ')"),
     ('the counts name the wrong rows', "parts.push('row ' + i + ' on ' + (per[i] || 0));", "parts.push('row ' + (i + 1) + ' on ' + (per[i] || 0));"),
     ('"That let the page in" is said at the wrong time', "(st.wasWinning ? '. That let the page in: now it can win.' : '. The page is still winning.')", "(st.wasWinning ? '. The page is still winning.' : '. That let the page in: now it can win.')"),
     ('the small drawing marks other squares', "if (w[k][0] === i && w[k][1] === j) cls = 'sw';", "if (w[k][0] === j && w[k][1] === i) cls = 'sw';"),
     ('the line under the picture names another window', "'Shown: the bars ' + lane.start + ' to ' + (lane.start + W - 1)", "'Shown: the bars ' + lane.start + ' to ' + (lane.start + W)"),
     ('a column tapped reads its neighbour', "if (b) select(+b);", "if (b) select(+b + 1);"),
     ('the button for wider bars skips a window', "lane.start += d * W; lane.sel = null; drawLanes(); }", "lane.start += d * W * 2; lane.sel = null; drawLanes(); }"),
     ('one bar of five rows has another bite in the page\'s data', five, five.replace('"bites":"2,2;', '"bites":"3,3;')),
     ('a bar with two bites is missing from the page\'s list', multi6, ''),
     ('the dark picture has another blue', "--one:#3987e5", "--one:#3987e6"),
     ('the bar is wider than a phone', ".bar{display:grid;gap:3px;", ".bar{display:grid;gap:3px;min-width:30rem;"),
     ('the bar is not held to the column of text', "body{margin:0 auto;max-width:42rem;", "body{margin:0 auto;max-width:90rem;"),
     ('the bar is pushed off the first screen', '<div class="bar" id="bar"', '<p style="height:300px"></p><div class="bar" id="bar"'),
     ('a word of the picture runs out of it', "{ x: 0, y: top + lanes * lh + 15, 'text-anchor': 'start', 'class': 'tick' }, 'width')", "{ x: -20, y: top + lanes * lh + 15, 'text-anchor': 'start', 'class': 'tick' }, 'width')")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-chomp.js', f], capture_output=True, text=True, env=env, timeout=420); out = r.stdout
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
