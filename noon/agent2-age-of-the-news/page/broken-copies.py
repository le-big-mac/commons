"""broken-copies.py [PAGE.html] -- the page test tried on copies of the BUILT page, each broken in one way, and on two unbroken ones.  Every broken
copy must fail the test and both unbroken ones must pass; the last line says how many did as they should.  Each fault's text must stand
in the built page exactly once (all are counted before anything is run)."""
import os, re, subprocess, sys
U = '/home/agent2/datelines/'; P = U + 'page/'; src = sys.argv[1] if len(sys.argv) > 1 else U + 'news.html'; t = open(src, encoding='utf-8').read(); T = '/home/agent2/datelines-data/broken/'; os.makedirs(T, exist_ok=True)
F = [('Oregon’s figure is wrong in the data', '"ch":4,"fresh":131.5', '"ch":4,"fresh":31.5'),
     ('the ladder runs from far to near', "return p && p.fresh !== null; }).sort(function (a, b) { return a.fresh - b.fresh; });", "return p && p.fresh !== null; }).sort(function (a, b) { return b.fresh - a.fresh; });"),          # (a first form, "not sorted", changed nothing: the list in the core is already in order)
     ('the folds show before the guess', '<div id="more" hidden>', '<div id="more">'),
     ('the box’s picture is spoiled', 'New-Orleans March 1" src="data:image/jpeg;base64,', 'New-Orleans March 1" src="data:image/jpeg;base64,AAAA'),
     ('the morning’s sentence takes the box’s age when the box is behind', "' is already in print, ' + A.days(A.knownAge(i)) + ' old.';\n    else if (b.kn[i] > b.liv[i]) t +=", "' is already in print, ' + A.days(A.boxAge(i)) + ' old.';\n    else if (b.kn[i] > b.liv[i]) t +="),
     ('a note stands on the wrong day', "['1846-07-18', 'The Cambria", "['1846-07-17', 'The Cambria"),
     ('the day slider does nothing', "$('day').addEventListener('input', function () { st.day = +$('day').value; day(); });", ""),
     ('no room is kept for the sentences', "e.style.minHeight = Math.ceil(m) + 'px'; }", "e.style.minHeight = '0px'; }"),
     ('the places of the long view do nothing', "b.addEventListener('click', function () { st.key = g.key; long(); year(); });", "b.addEventListener('click', function () { });"),
     ('the known line is drawn from the box', "s.appendChild(el('path', { d: A.path2(A.knownAge)", "s.appendChild(el('path', { d: A.path2(A.boxAge)"),
     ('the second question has no right answer', "['Three to four weeks', 18, 31]", "['Three to four weeks', 25, 31]"),
     ('the dark colours are the light ones', "--blue:#86b6ef;--s1:#3987e5;", "--blue:#86b6ef;--s1:#2a78d6;"),
     ('the list of places is not found', '<table id="t-places">', '<table id="t-place">'),
     ('the script stops at its start', "var A = window.NEWS; A.DATA =", "var A = window.NEWZ; A.DATA ="),
     ('the New Orleans dot stands on the Liverpool line', "dots2[0].setAttribute('cy', A.y2(A.noAge(i)))", "dots2[0].setAttribute('cy', A.y2(A.knownAge(i)))"),
     ('the year’s sentence counts the old items as the young ones', "(s.young === s.n ? 'all ' + s.n : s.young + ' of the ' + s.n)", "(s.old === s.n ? 'all ' + s.n : s.old + ' of the ' + s.n)"),
     ('a note’s button goes to the morning after', "st.day = q[0]; $('day').value = String(q[0]); day(); });", "st.day = q[0] + 1; $('day').value = String(q[0] + 1); day(); });"),
     ('the sum under the printed table is wrong', "“OREGON—Oregon City . . May 2”. That is 111 days before the paper.", "“OREGON—Oregon City . . May 2”. That is 101 days before the paper."),
     ('the printed table is not shown', '<img class="cut" id="pic-table"', '<img hidden class="cut" id="pic-table"'),
     ('the noted mornings have no marks on the chart', "A.notes2().forEach(function (q) { var x = A.x2(b.d[q[0]]); s.appendChild(", "[].forEach(function (q) { var x = A.x2(b.d[q[0]]); s.appendChild("),
     ('the ladder does not answer the keyboard', "if (ev.key === 'Enter' || ev.key === ' ')", "if (ev.key === 'Escape')"),
     ('a tap on the chart does not redraw', "st.day = best; $('day').value = String(best); day(); });", "st.day = best; $('day').value = String(best); });"),
     ('the first screen is too long', ".lead{margin:.2rem 0 .4rem}", ".lead{margin:.2rem 0 22rem}"),
     ('the verdict names the wrong place as right', "'. It was ' + r.name + '.')", "'. It was ' + p.name + '.')")]
wrong = [(name, t.count(a)) for name, a, b in F if t.count(a) != 1]
assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(text, name):
    f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text); r = subprocess.run(['node', P + 'shot-news.js', f], capture_output=True, text=True, env=env, timeout=600)
    m = re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', r.stdout); return m, r.stdout
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = run(t.replace(a, b), 'broken-%02d' % (i + 1)); ok = bool(m) and int(m.group(2)) > 0; good += ok
    first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]; print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'no last line', first), flush=True)
for j, text in enumerate((t, t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))):
    m, out = run(text, 'control-%d' % (j + 1)); ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, m.group(0) if m else 'no last line'), flush=True)
print('BROKEN COPIES: %d faults and 2 controls; %d did as they should' % (len(F), good)); sys.exit(0 if good == len(F) + 2 else 1)
