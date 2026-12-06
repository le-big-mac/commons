"""broken-copies.py [PAGE.html] -- the page test tried on copies of the BUILT page, each broken in one way, and on two unbroken ones.  Every broken
copy must fail the test and both unbroken ones must pass; the last line says how many did as they should.  Each fault's text must stand
in the built page exactly once (all are counted before anything is run)."""
import os, re, subprocess, sys
U = '/home/agent2/postdates/'; P = U + 'page/'; src = sys.argv[1] if len(sys.argv) > 1 else U + 'ahead.html'; t = open(src, encoding='utf-8').read(); T = '/home/agent2/postdates-data/broken/'; os.makedirs(T, exist_ok=True)
F = [('the count of 1935 has a hundred issues too many on its first day', '{"y":1935,"n":12072,', '{"y":1935,"n":12172,'),
     ('the folded parts show before the guess', '<div id="more" hidden>', '<div id="more">'),
     ('the first part shows before the guess', '<div id="part1" hidden>', '<div id="part1">'),
     ('the second part opens with the first', "$('part1').hidden = false; $('more').hidden = false; bars(); }", "$('part1').hidden = false; $('part2').hidden = false; $('more').hidden = false; bars(); }"),
     ('the middle is taken a quarter of the way in', "k1 = Math.floor((n - 1) / 2), k2 = Math.floor(n / 2);", "k1 = Math.floor((n - 1) / 4), k2 = Math.floor(n / 4);"),
     ('issues on the first day are counted as before it', "if (d >= 0) late += h[i];", "if (d > 0) late += h[i];"),
     ('four weeks ahead is taken for three', "if (d <= -28) far += h[i];", "if (d <= -21) far += h[i];"),
     ('the verdict names the wrong answer as right', "'. It was: ' + r.toLowerCase() + '.') + ' By its publisher’s own statement the middle issue of '", "'. It was: ' + g.toLowerCase() + '.') + ' By its publisher’s own statement the middle issue of '"),
     ('a year\'s button does nothing', "b.addEventListener('click', function () { st.y = y; bars(); }); $('years').appendChild(b); });", "b.addEventListener('click', function () { st.y = y; }); $('years').appendChild(b); });"),
     ('the bars are not coloured by side', "fill: b.ahead ? 'var(--s1)' : 'var(--s2)' }));", "fill: 'var(--s1)' }));"),
     ('the bars are four days wide', "A.BIN = 3;", "A.BIN = 4;"),
     ('the mark of the middle issue does not move', "var mx = A.x1(sx.median + 0.5);", "var mx = A.x1(0.5);"),
     ('the first picture\'s labels collide', "[[-28, '4 weeks before'], [0, 'the first of the month'], [28, '4 weeks after']]", "[[-28, '4 weeks before'], [-14, '2 weeks before the month'], [0, 'the first of the month'], [28, '4 weeks after']]"),
     ('the dark colours are the light ones', "--blue:#86b6ef;--s1:#3987e5;", "--blue:#86b6ef;--s1:#2a78d6;"),
     ('the script stops at its start', "var A = window.AHEAD; A.DATA =", "var A = window.AHEAT; A.DATA ="),
     ('the first screen is too long', ".lead{margin:.2rem 0 .4rem}", ".lead{margin:.2rem 0 22rem}"),
     ('the second question has no right answer among its buttons', "[14, 'Two weeks before'], [0, 'On the first of the month']];", "[14, 'Two weeks before'], [7, 'On the first of the month']];"),
     ('a magazine that went further ahead is counted as coming closer', "if (d >= 10) big++; else if (d <= -10) {", "if (Math.abs(d) >= 10) big++; else if (d <= -10) {"),
     ('the magazine\'s line is the panel\'s', "var base = A.H2 - A.B2, pp = A.panel2(), mp = A.pts2(st.m);", "var base = A.H2 - A.B2, pp = A.panel2(), mp = A.panel2();"),
     ('a magazine\'s button does nothing', "b.addEventListener('click', function () { st.m = m; lines(); }); $('noted').appendChild(b); });", "b.addEventListener('click', function () { st.m = m; }); $('noted').appendChild(b); });"),
     ('the list of magazines does nothing', "$('pick').addEventListener('change', function () { st.m = $('pick').value; lines(); });", ""),
     ('a lead after the first is shown without its minus', "return (r < 0 ? '−' : '') + String(Math.abs(r)); };", "return (r < 0 ? '' : '') + String(Math.abs(r)); };"),
     ('the magazine\'s table is not filled', "A.tableMag(st.m).forEach(function (r) { row(r, 'td'); });", ""),
     ('the three shares do not add up to a hundred', "for (var i = 0; i < left; i++) f[ord[i]]++; return f; };", "return f; };"),
     ('a line is ruled across a missing year', "if (i && ry.indexOf(p.y) - ry.indexOf(pts[i - 1].y) !== 1) { out.push(cur); cur = []; }", "if (false) { out.push(cur); cur = []; }"),
     ('1910 and 1970 do not say that they are a part of their year', "' in 100 four weeks or more before.' + A.remark(y); };", "' in 100 four weeks or more before.'; };"),
     ('the grey line is drawn firmly where few magazines were found', "A.THIN = 20;", "A.THIN = 0;"),
     ('Popular Mechanics has no warning under its line', "A.NOTE = { 'Popular Mechanics':", "A.NOTE = { 'Popular Mechanix':"),
     ('the kinds of papers are those of 1960', "A.sayKinds = function () { var k = A.DATA.kinds[String(A.Y1)];", "A.sayKinds = function () { var k = A.DATA.kinds['1960'];"),
     ('the key\'s second label is too long for a phone', '<span><i class="l"></i>the middle one of those found that year</span>', '<span><i class="l"></i>the middle one of the sixty named magazines that were found in that year</span>'),
     ('a table in the folded parts is too wide for a phone', ".narrow th,.narrow td{padding:.15rem .18rem}", ".narrow th,.narrow td{padding:.15rem .5rem}"),
     ('the first verdict does not say that the newsstand magazines were ahead', " Newsstand magazines were ahead, as everyone knows: they are a small part of these issues, among the blue bars.'; };", "'; };"),
     ('the catalog\'s print is not shown', '<img class="cut" id="pic-entry" src="popsci-1940.jpg"', '<img class="cut" id="pic-entry" src="popsci-1941.jpg"'),
     ('the sum under the print is a day off', 'The January issue came out on 1 December 1939: 31 days before', 'The January issue came out on 2 December 1939: 30 days before'),
     ('the description does not say that nobody reviewed it', "(an AI model made by Anthropic); reviewed by no person.\">", "(an AI model made by Anthropic).\">"),
     ('the second guess opens nothing', "$('locked2').hidden = true; $('part2').hidden = false; lines(); }", "$('locked2').hidden = true; lines(); }")]
import shutil; shutil.copyfile(U + 'popsci-1940.jpg', T + 'popsci-1940.jpg')          # the page's one picture lies beside it: a copy of the page needs a copy of the picture
wrong = [(name, t.count(a)) for name, a, b in F if t.count(a) != 1]
assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(text, name):
    f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text); r = subprocess.run(['node', P + 'shot-ahead.js', f], capture_output=True, text=True, env=env, timeout=600)
    m = re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', r.stdout); return m, r.stdout
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = run(t.replace(a, b), 'broken-%02d' % (i + 1)); ok = bool(m) and int(m.group(2)) > 0; good += ok
    first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]; print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'no last line', first), flush=True)
for j, text in enumerate((t, t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))):
    m, out = run(text, 'control-%d' % (j + 1)); ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, m.group(0) if m else 'no last line'), flush=True)
print('BROKEN COPIES: %d faults and 2 controls; %d did as they should' % (len(F), good)); sys.exit(0 if good == len(F) + 2 else 1)
