"""broken-copies.py [PAGE.html] -- the page test tried on copies of the BUILT page, each broken in one way, and on two unbroken ones.  Every broken
copy must fail the test and both unbroken ones must pass; the last line says how many did as they should.  Each fault's text must stand
in the built page exactly once (all are counted before anything is run)."""
import json, os, re, shutil, subprocess, sys
U = '/home/agent2/pansy/'; P = U + 'page/'; src = sys.argv[1] if len(sys.argv) > 1 else U + 'nickel.html'; t = open(src, encoding='utf-8').read(); T = '/home/agent2/pansy-data/broken/'; os.makedirs(T, exist_ok=True)
D = json.loads(re.search(r'/\*DATA\*/(.*?)/\*END\*/', t, re.S).group(1)); dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
c20 = next(c for r in D['years'] if r['y'] == 1920 for c in r['cats'] if c['m'] == 10); fs = next(o for o in D['panel']['houses'] if o['h'] == 'Farmer Seed and Nursery Co'); fs2 = dict(fs, m=fs['m'][:5] + [10] + fs['m'][6:]); assert fs['m'][5] == 5
F = [('a catalog of 1920 drawn by lot has five cents for ten', dump(c20), dump(dict(c20, m=5))),
     ('Farmer Seed stays at ten cents in 1920', dump(fs), dump(fs2)),
     ('prices at large in 1932 are a quarter too high', '"1932":41.0', '"1932":51.0'),
     ('the folded parts show before the guess', '<div id="more" hidden>', '<div id="more">'),
     ('the page shows before the guess', '<div id="part1" hidden>', '<div id="part1">'),
     ('the verdict says ten', "'. The print says five.')", "'. The print says ten.')"),
     ('the right answer is taken to be ten cents', "A.RIGHT1 = 'Five cents';", "A.RIGHT1 = 'Ten cents';"),
     ('the right answer is not among the buttons', "A.Q1 = ['Five cents', 'Ten cents', 'Fifteen cents'];", "A.Q1 = ['Ten cents', 'Fifteen cents'];"),
     ('a nickel is taken for a dime and a dime for a nickel', "return m === 5 ? 'n' : m === 10 ? 'd' :", "return m === 5 ? 'd' : m === 10 ? 'n' :"),
     ('the houses that went back are counted as going up', "else if (A.hi(a) && b === 5) t.back++;", "else if (A.hi(a) && b === 5) t.up++;"),
     ('the sentence on the other houses gives the wrong count of those that came back', "' stayed above it in 1920 and ' + r[0] + ' came back to five.", "' stayed above it in 1920 and ' + r[1] + ' came back to five."),
     ('the years before the war are two, not three', "[1915, 1916, 1917].forEach(function (y) { var c = A.pcount(y); k += c.k; n += c.n; });", "[1915, 1916].forEach(function (y) { var c = A.pcount(y); k += c.k; n += c.n; });"),
     ('a noted year of the houses does nothing', "function () { st.py = y; shares(); })); });", "function () { st.py = y; })); });"),
     ('the list of the houses\' years does nothing', "$('pick-pyear').addEventListener('change', function () { st.py = +$('pick-pyear').value; shares(); });", ""),
     ('a tap on the houses\' columns does nothing', "$('shares').addEventListener('click', function (ev) { st.py = A.pyearAt(svgY($('shares'), ev).x); shares(); });", ""),
     ('a noted house does nothing', "function () { st.h = h; grid(); })); });", "function () { st.h = h; })); });"),
     ('the list of houses does nothing', "$('pick-house').addEventListener('change', function () { st.h = $('pick-house').value; grid(); });", ""),
     ('a tap on a row gives the row below', "Math.floor((yy - A.T3) / A.R3)))", "Math.floor((yy - A.T3) / A.R3) + 1))"),
     ('a noted year of the first count does nothing', "function () { st.y = y; year(); })); });", "function () { st.y = y; })); });"),
     ('the list of the first count\'s years does nothing', "$('pick-year').addEventListener('change', function () { st.y = +$('pick-year').value; year(); });", ""),
     ('a tap on the first count\'s columns does nothing', "$('units').addEventListener('click', function (ev) { st.y = A.yearAt(svgY($('units'), ev).x); year(); });", ""),
     ('the dark colours are the light ones', "--blue:#86b6ef;--s1:#3987e5;", "--blue:#86b6ef;--s1:#2a78d6;"),
     ('the houses\' columns are all of one colour', "fill: FILL[b.c] }));", "fill: FILL.n }));"),
     ('the script stops at its start', "var A = window.NICKEL; A.DATA =", "var A = window.NICKEX; A.DATA ="),
     ('the first screen is too long', ".lead{margin:.2rem 0 .4rem}", ".lead{margin:.2rem 0 22rem}"),
     ('prices at large are counted from 1900', "return Math.round(100 * A.DATA.cpi[String(y)] / A.DATA.cpi['1890']); };", "return Math.round(100 * A.DATA.cpi[String(y)] / A.DATA.cpi['1900']); };"),
     ('the years under a picture fall outside it', "{ x: xf(y), y: base + 12,", "{ x: xf(y), y: base + 30,"),
     ('a folded table is too wide for a phone', ".narrow th,.narrow td{padding:.15rem .35rem;", ".narrow th,.narrow td{padding:.15rem 1.6rem;"),
     ('the print is wider than the screen', "img.cut{display:block;max-width:100%;", "img.cut{display:block;max-width:none;"),
     ('the description does not say that no person reviewed it', "; written by an AI; reviewed by no person.\">", "; written by an AI.\">"),
     ('a house\'s sentence leaves out the years without a catalog', "+ (miss.length === 0 ? '' :", "+ (true ? '' :"),
     ('years without a catalog are drawn as squares', "if (m) out.push({ i: i, j: j,", "if (true) out.push({ i: i, j: j,"),
     ('the words under the print of 1919 give the price of 1920', "Packet 10c, oz. 15c, ¼ lb. 25c, lb. 60c, prepaid.\">", "Packet 5c, oz. 15c, ¼ lb. 25c, lb. 60c, prepaid.\">"),
     ('the page opens on another house', "A.NOTEDH = ['Farmer Seed and Nursery Co', 'Hallawell Seed Company',", "A.NOTEDH = ['Hallawell Seed Company', 'Farmer Seed and Nursery Co',"),
     ('a house that lost a tenth of its nickel packets is counted as losing a quarter', "if (b - a <= -0.25) down++;", "if (b - a <= -0.10) down++;"),
     ('the print of 1925 under "Why 1925?" is the print of 1924', 'src="spine-1925.png"', 'src="spine-1924.png"'),
     ('the print shown before the guess is the print of 1920', 'src="asparagus-1919.png"', 'src="asparagus-1920.png"'),
     ('a house at seven and a half cents is counted as one at five', "A.hi = function (m) { return m > 5; };", "A.hi = function (m) { return m >= 10; };"),
     ('the price line under the houses is not drawn', "    index2(); $('say-pyear').textContent", "    $('say-pyear').textContent"),
     ('a column of the first count stacks ten cents under five', "A.ORDER = ['n', 'o', 'd', 'm'];", "A.ORDER = ['d', 'o', 'n', 'm'];")]
for pic in ('asparagus-1919.png', 'asparagus-1920.png', 'spine-1924.png', 'spine-1925.png', 'inland-1919.png'): shutil.copyfile(U + pic, T + pic)          # the page's pictures lie beside it: a copy of the page needs copies of them
shutil.copyfile(P + 'points-words.json', T + 'points-words.json')
wrong = [(name, t.count(a)) for name, a, b in F if t.count(a) != 1]
assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(text, name):
    f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text); r = subprocess.run(['node', P + 'shot-nickel.js', f], capture_output=True, text=True, env=env, timeout=600)
    m = re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', r.stdout); return m, r.stdout
good = 0
for i, (name, a, b) in enumerate(F):
    m, out = run(t.replace(a, b), 'broken-%02d' % (i + 1)); ok = bool(m) and int(m.group(2)) > 0; good += ok
    first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')[:150]; print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'no last line', first), flush=True)
for j, text in enumerate((t, t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))):
    m, out = run(text, 'control-%d' % (j + 1)); ok = bool(m) and int(m.group(2)) == 0; good += ok; print('%s  control %d (unbroken): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, m.group(0) if m else 'no last line'), flush=True)
print('BROKEN COPIES: %d faults and 2 controls; %d did as they should' % (len(F), good)); sys.exit(0 if good == len(F) + 2 else 1)
