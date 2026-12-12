"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../hottest-day.html; with "draft"
../hottest-day-draft.html), each broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never
reach its last line) and the unbroken ones must pass; the last line says how many did as they should.  Each fault's text must
stand in the built page exactly once (all are counted before anything is run).  The copies stand in a scratch folder."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/hotday/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['3'])[0])
t = open(U + ('hottest-day-draft.html' if draft else 'hottest-day.html'), encoding='utf-8').read(); T = '/home/agent2/hotday-data/broken/'; os.makedirs(T, exist_ok=True)
N = json.load(open(U + 'numbers.json', encoding='utf-8'))['N']
flat = 'highest for %s days, from %s to %s' % (N['ALLTOP_N'], N['ALLTOP_FROM'], N['ALLTOP_TO'])
F = [('the longest day is put a day late', "var JUN21 = 171, DEC21 = 354,", "var JUN21 = 172, DEC21 = 354,"),
     ('the shortest day is put a day early', "var JUN21 = 171, DEC21 = 354,", "var JUN21 = 171, DEC21 = 353,"),
     ('the last wave is left out of the fitted curve', "for (k = 1; k <= n; k++) { a = 0; b = 0;", "for (k = 1; k < n; k++) { a = 0; b = 0;"),
     ('cosine and sine are swapped in the fit', "a += curve[t] * Math.cos(k * W * t); b += curve[t] * Math.sin(k * W * t);", "a += curve[t] * Math.sin(k * W * t); b += curve[t] * Math.cos(k * W * t);"),
     ('the running mean leaves out its last day', "for (j = -h; j <= h; j++) s += curve[(t + j + 365) % 365];", "for (j = -h; j < h; j++) s += curve[(t + j + 365) % 365];"),
     ('the coldest day is the warmest', "function coldest(curve, how) { return lag(extreme(curve, how, -1), DEC21); }", "function coldest(curve, how) { return lag(extreme(curve, how, 1), DEC21); }"),
     # (a fault tried until the page gave whole days: the fitted top looked for on whole days only.  The page now names the day
     #  and counts whole days from it, so that fault changes nothing a visitor can see, and the test rightly lets it pass.)
     ('the band is a whole degree deep', "var t = C.top(raw, st.how, 50, winter ? -1 : 1)", "var t = C.top(raw, st.how, 100, winter ? -1 : 1)"),
     ('in winter the band is the summer\'s', "var t = C.top(raw, st.how, 50, winter ? -1 : 1)", "var t = C.top(raw, st.how, 50, 1)"),
     ('the sentence names a way wrongly', "r31: 'a month’s running mean (31 days)'", "r31: 'a month’s running mean (30 days)'"),
     ('the month\'s button gives five days', 'data-how="r31" aria-pressed="true">a month&#8217;s mean</button>', 'data-how="r5" aria-pressed="true">a month&#8217;s mean</button>'),
     ('the page opens on two waves', "var st = { curve: null, how: 'r31',", "var st = { curve: null, how: 'w2',"),
     ('a name on the row of dots lies over a neighbour', "{ x: pts[i][0] > 330 ? pts[i][0] + 6 : pts[i][0], y: pts[i][1] - 9, 'text-anchor': pts[i][0] > 330 ? 'end' : 'middle', 'class': 'dotlab' }", "{ x: pts[i][0] - 6, y: pts[i][1] + 3.5, 'text-anchor': 'end', 'class': 'dotlab' }"),
     ('the faint mark shows another smoothing\'s day', "var e31 = start + (winter ? C.coldest(raw, 'r31') : C.warmest(raw, 'r31'));", "var e31 = start + (winter ? C.coldest(raw, 'r5') : C.warmest(raw, 'r5'));"),
     ('the faint mark stays when the month\'s mean is chosen', "if (st.how !== 'r31') { var e31", "if (st.how !== 'r99') { var e31"),
     ('the days are counted from the day before it is rounded', "var n = C.roundHalfEven(start + lagv) - start;", "var n = Math.floor(lagv);"),
     ('the band takes in days that lie apart from the top', "while (n < 365 && sign * s[(b + 1) % 365] >= mx - tol * k) { b = (b + 1) % 365; n++; }", "while (n < 365 && sign * s[(b + 1) % 365] >= mx - 4 * tol * k) { b = (b + 1) % 365; n++; }"),
     ('the three-wave button gives two waves', 'data-how="w3" aria-pressed="false">three waves</button>', 'data-how="w2" aria-pressed="false">three waves</button>'),
     ('the summer view begins in May', "if (st.view === 'summer') return [151, 122];", "if (st.view === 'summer') return [120, 122];"),
     ('the winter view is the summer', "if (st.view === 'winter') return [304, 135];", "if (st.view === 'winter') return [151, 135];"),
     ('a tapped day is read one day late', "var d = (s[0] + i) % 365, c = $('cross');", "var d = (s[0] + i + 1) % 365, c = $('cross');"),
     ('the label on the warmest day shows the day after', "'class': 'extlab', id: 'extlab' }, C.dateOf(extDay)));", "'class': 'extlab', id: 'extlab' }, C.dateOf(extDay + 1)));"),
     ('the faint label of the month\'s-mean day takes its first place whether or not it is clear', "found = clearBox(rl.getBBox()); }", "found = true; }"),
     ('"warmest" and "coldest" are swapped in the sentence', "': the ' + (winter ? 'coldest' : 'warmest') + ' day is '", "': the ' + (winter ? 'warmest' : 'coldest') + ' day is '"),
     ('a mean curve is not called one', "return st.curve.mean ? st.curve.name + ' (their mean curve)' : st.curve.name;", "return st.curve.name;"),
     ('a tapped dot names its neighbour', "var p = st.pts[pi], s = D.stations[p[2]], ring = $('ring');", "var p = st.pts[pi], s = D.stations[p[2] + 1], ring = $('ring');"),
     ('the dots are placed by the winter lag', "bin = Math.round(dx(s[5]) / BIN);", "bin = Math.round(dx(s[6]) / BIN);"),
     ('a row counts one station too many', "ROWS[r][1] + ': ' + mine.length", "ROWS[r][1] + ': ' + (mine.length + 1)"),
     ('the dot\'s sentence gives the bottom\'s day for the top\'s', "its year tops on ' + C.dateOf(C.JUN21 + s[5]) + ', '", "its year tops on ' + C.dateOf(C.JUN21 + s[6]) + ', '"),
     ('a chosen dot does not draw its year', "    if (key) pick(key);", "    if (key && false) pick(key);"),
     ('Helgoland\'s curve has lost its key', '"name":"Helgoland","key":"02115"', '"name":"Helgoland","key":"0211X"'),
     ('a station is missing from the row of dots', '["Zehdenick",51,', '["Zehdenick",51,'.replace('Zehdenick', 'Zehdenick II')),
     ('a figure of the opening paragraph is another', flat, flat.replace('highest for %s days' % N['ALLTOP_N'], 'highest for %d days' % (int(N['ALLTOP_N']) + 1))),
     ('the islands\' span is another', 'lateness stayed between %s and %s days in 95 of every 100 of them' % (N['C_ISL_S_W2_LO'], N['C_ISL_S_W2_HI']), 'lateness stayed between %s and %s days in 95 of every 100 of them' % (N['C_ISL_S_W2_LO'], '13.9')),
     ('the list of stations is too low for a thumb', ".line select{max-width:100%;padding:.3rem .5rem}", ".line select{max-width:100%;padding:.1rem .5rem;min-height:1.6rem}"),
     ('the chart is wider than a phone', "svg{display:block;width:100%;", "svg{display:block;width:125%;"),
     ('the chart is pushed off the first screen', '<svg id="chart"', '<p style="height:420px"></p><svg id="chart"'),
     ('the foot links to the folder', 'start with <a href="README.md">README.md</a>', 'start with <a href="./">README.md</a>'),
     ('in the dark the curve keeps its light blue', "--one:#3987e5", "--one:#2a78d6"),
     ('a fold has another name', '<details id="f-winter">', '<details id="f-winter2">'),
     ('a fold stands open', '<details id="f-known">', '<details id="f-known" open>'),
     ('a table cannot be pushed sideways', ".tw{overflow-x:auto}", ".tw{overflow-x:visible}"),
     ('the last month\'s name is cut at the chart\'s edge', "x: Math.min(xOf(acc + 14), X1 - 9), y: Y1 + 14", "x: xOf(acc + 14), y: Y1 + 14"),
     ('a table is wider than a phone', ".narrow table{font-size:.8rem;", ".narrow table{font-size:.8rem;min-width:34rem;")]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
same = [n for n, a, b in F if a == b]; assert not same, same
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    for extra in ('README.md',):          # the files the page links to stand beside the copies, so that an unbroken copy's links lead somewhere
        if not os.path.exists(T + extra): open(T + extra, 'w').write('a stand-in for the test\n')
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-hotday.js', f], capture_output=True, text=True, env=env, timeout=420); out = r.stdout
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
