"""broken-copies.py [PAGE.html] -- the page test tried on copies of the BUILT page, each broken in one way, and on two unbroken ones.  Every broken
copy must fail the test and both unbroken ones must pass; the last line says how many did as they should.  Each fault's text must stand
in the built page exactly once (all are counted before anything is run)."""
import os, re, subprocess, sys
U = '/home/agent2/beaumont/'; P = U + 'page/'; src = sys.argv[1] if len(sys.argv) > 1 else U + 'stomach.html'; t = open(src, encoding='utf-8').read(); T = '/home/agent2/beaumont-data/broken/'; os.makedirs(T, exist_ok=True)
F = [('the rice row has a second meal in the data', '{"n":1,"a":"Rice","p":"Boiled","t":60,"m":[[', '{"n":1,"a":"Rice","p":"Boiled","t":60,"m":[[0,0],['),
     ('the table’s time for rice is wrong in the data', '{"n":1,"a":"Rice","p":"Boiled","t":60,', '{"n":1,"a":"Rice","p":"Boiled","t":75,'),
     ('the folds show before the guess', '<div id="more" hidden>', '<div id="more">'),
     ('the first part shows before the guess', '<div id="part1" hidden>', '<div id="part1">'),
     ('a row with other times is called exact', "return t.some(function (m) { return m.min === r.t; }) ? 'exact' : 'other'; };", "return t.some(function (m) { return m.min !== r.t; }) ? 'exact' : 'other'; };"),
     ('the list of rows does nothing', "$('pick').addEventListener('change', function () { go(+$('pick').value); });", ""),
     ('a button goes to the wrong row', "b.addEventListener('click', function () { go(x[0]); }); $('noted').appendChild(b); });", "b.addEventListener('click', function () { go(x[0] + 1); }); $('noted').appendChild(b); });"),
     ('the list of rows shows the times', "o.value = String(r.n); o.textContent = A.name(r); $('pick').appendChild(o); });", "o.value = String(r.n); o.textContent = A.name(r) + ', ' + A.hm(r.t); $('pick').appendChild(o); });"),
     ('the meals of a row are not listed', "ls.forEach(function (x) { var li = document.createElement('li'); li.textContent = x; ol.appendChild(li); }); }", "ls.slice(0, 3).forEach(function (x) { var li = document.createElement('li'); li.textContent = x; ol.appendChild(li); }); }"),
     ('the list of meals stays open from row to row', "$('list-row').hidden = ls.length < 2; $('list-row').open = false;", "$('list-row').hidden = ls.length < 2;"),
     ('a fit among many meals is not played down', "if (ex.length && c >= A.CHANCE) s += ' That says little: '", "if (ex.length && c >= 2 * A.CHANCE * 2) s += ' That says little: '"),
     ('the strictest count is the loosest', "strict.sheet + ' rows have such a meal, not '", "strict.both + ' rows have such a meal, not '"),
     ('the dots lie on one another', "- (seen[k] - 1) * A.DOT, kind: A.kind(r) }); }); return out; };", "- 0 * A.DOT, kind: A.kind(r) }); }); return out; };"),
     ('the second question has no right answer among its buttons', "A.ROW2 = 41; A.Q2 = [150, 175, 225, 270];", "A.ROW2 = 41; A.Q2 = [150, 180, 225, 270];"),
     ('the dark colours are the light ones', "--blue:#86b6ef;--s1:#3987e5;", "--blue:#86b6ef;--s1:#2a78d6;"),
     ('the script stops at its start', "var A = window.STOMACH; A.DATA =", "var A = window.STOMACK; A.DATA ="),
     ('a tap on the picture does not redraw', "st.i = best; row(); });", "st.i = best; });"),
     ('the first screen is too long', ".lead{margin:.2rem 0 .4rem}", ".lead{margin:.2rem 0 22rem}"),
     ('the verdict names the wrong answer as right', "'✗ You said ' + g.toLowerCase() + '. The book has ' + r.toLowerCase() + '.') + ' One evening", "'✗ You said ' + g.toLowerCase() + '. The book has ' + g.toLowerCase() + '.') + ' One evening"),
     ('the hours of the afternoon are called morning', "+ (h < 12 ? ' a.m.' : ' p.m.'); };", "+ (h < 24 ? ' a.m.' : ' p.m.'); };"),
     ('the table’s line stands among the meals', "sv.appendChild(el('line', { id: 'tline', x1: A.xs(t), y1: 16, x2: A.xs(t),", "sv.appendChild(el('line', { id: 'tline', x1: A.xs(t + 60), y1: 16, x2: A.xs(t + 60),"),
     ('the table’s line is jammed against the edge', "A.H2 = 86; A.S0 = 120; A.S1 = 345;", "A.H2 = 86; A.S0 = 170; A.S1 = 345;"),
     ('the meals’ dots are not drawn', "A.strip2().forEach(function (d) { sv.appendChild(", "[].forEach(function (d) { sv.appendChild("),
     ('the meals’ dots wear the colour of a fit', "r: 4, 'class': 'mdot', fill: 'var(--s2)' })); }); }", "r: 4, 'class': 'mdot', fill: 'var(--s1)' })); }); }"),
     ('the count under the second picture is not shown', "$('do2').textContent = A.sayMany(); strip(); }", "strip(); }"),
     ('the description does not say that nobody reviewed it', "(an AI model made by Anthropic); reviewed by no person.\">", "(an AI model made by Anthropic).\">"),
     ('a mixed meal is not called so', "(ms[0].mixed ? ', though other things were eaten with it.' : '.')", "(ms[0].string ? ', though other things were eaten with it.' : '.')"),
     ('the note on what blue does not mean is gone', '<p class="say note" id="blue-note">Blue means only that the times agree, not that the table’s figure came from that meal.</p>', '<p class="say note" id="blue-note"></p>'),
     ('“gone by” is explained under a row without a meal', "$('gone').hidden = !A.hasClock(r);", ""),
     ('a sibling row’s meal of the table’s time is not told', "A.sibling(r) ? ' That is not the table’s time.' + A.saySibling(r, false) :", "false ? ' That is not the table’s time.' + A.saySibling(r, false) :"),
     ('a sibling’s meal is told without the word on chance', "+ '. That may be chance: the table has ' + A.DATA.sibling.found +", "+ '.' + '' + String(A.DATA.sibling.found).slice(9) +"),
     ('the second part opens with the first', "$('part1').hidden = false; $('more').hidden = false; dots(); row(); }", "$('part1').hidden = false; $('part2').hidden = false; $('more').hidden = false; dots(); row(); }")]
wrong = [(name, t.count(a)) for name, a, b in F if t.count(a) != 1]
assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(text, name):
    f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text); r = subprocess.run(['node', P + 'shot-stomach.js', f], capture_output=True, text=True, env=env, timeout=600)
    m = re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', r.stdout); return m, r.stdout
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = run(t.replace(a, b), 'broken-%02d' % (i + 1)); ok = bool(m) and int(m.group(2)) > 0; good += ok
    first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]; print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'no last line', first), flush=True)
for j, text in enumerate((t, t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))):
    m, out = run(text, 'control-%d' % (j + 1)); ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, m.group(0) if m else 'no last line'), flush=True)
print('BROKEN COPIES: %d faults and 2 controls; %d did as they should' % (len(F), good)); sys.exit(0 if good == len(F) + 2 else 1)
