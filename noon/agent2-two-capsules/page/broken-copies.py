"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../capsules.html; with "draft" ../capsules-draft.html),
each broken in one way, and on three unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones
must pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted
before anything is run).  The copies stand in a scratch folder with the print's picture and the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/reentry/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['5'])[0])
t = open(U + ('capsules-draft.html' if draft else 'capsules.html'), encoding='utf-8').read(); T = '/home/agent2/reentry-data/broken/'; os.makedirs(T + 'page', exist_ok=True); os.makedirs(T + 'looks', exist_ok=True)
for f in ('numbers.json', 'print-1958-same.png', 'print-1958-above.png', 'fig9-1958.png', 'page/core.js', 'page/points-words.json', 'looks/page-pair-look.out'): shutil.copyfile(U + f, T + f)
import json
N9 = json.load(open(U + 'numbers.json', encoding='utf-8'))['N']
F = [('the Earth pulls harder', 'A.EARTH = { R: 6371000.0, mu: 3.986004418e14 };', 'A.EARTH = { R: 6371000.0, mu: 4.1e14 };'),
     ('a g is 9.7', 'A.G0 = 9.80665;', 'A.G0 = 9.7;'),
     ('the air at the ground is thinner', 'TB = [288.15], PB = [101325.0];', 'TB = [288.15], PB = [100000.0];'),
     ('the layer above 32 km warms more slowly', 'LB = [-0.0065, 0.0, 0.0010, 0.0028, 0.0, -0.0028, -0.0020]', 'LB = [-0.0065, 0.0, 0.0010, 0.0025, 0.0, -0.0028, -0.0020]'),
     ('the even air thins faster', "return key === 'even' ? A.exponential(1.225, 7200.0) : A.std76; };", "return key === 'even' ? A.exponential(1.225, 7000.0) : A.std76; };"),
     ('the Moon\'s path is flatter than said', "{ key: 'moon', v: 11000.0, angle: 6.5,", "{ key: 'moon', v: 11000.0, angle: 6.0,"),
     ('the orbit\'s speed is less than said', "{ key: 'orbit', v: 7800.0, angle: 1.5,", "{ key: 'orbit', v: 7700.0, angle: 1.5,"),
     ('the steep path is steeper than said', "{ key: 'steep', v: 7000.0, angle: 30.0,", "{ key: 'steep', v: 7000.0, angle: 32.0,"),
     ('the drag is a tenth less', 'a = rho(h) * v * v / (2.0 * B);', 'a = rho(h) * v * v / (2.2 * B);'),
     ('the Earth\'s curve is left out', '(v / r - g / v) * Math.cos(gam)', '(0 * v / r - g / v) * Math.cos(gam)'),
     ('a fall starts at 100 km', 'h0 = o.h0 == null ? 120000.0 : o.h0', 'h0 = o.h0 == null ? 100000.0 : o.h0'),
     ('the second body is the first', "A.fly(P.v, P.angle, B2, { rho: rho, keep: true })]; };", "A.fly(P.v, P.angle, B1, { rho: rho, keep: true })]; };"),
     ('the guess "the heavy one" is marked wrong', "return '\\u2713 You said the heavy one. By", "return '\\u2717 You said the heavy one. By"),
     ('the guess "both the same" is marked right', "return 'Half right: \\u201cboth the same\\u201d stands in print,", "return '\\u2713 Right: \\u201cboth the same\\u201d stands in print,"),
     ('the guess "the light one" is marked right', "return '\\u2717 You said the light one. By", "return '\\u2713 You said the light one. By"),
     ('where a body is heading is rounded down', "return (Math.round(x.track[k][3] * 10 + 1e-9) / 10).toFixed(1); };", "return (Math.floor(x.track[k][3] * 10) / 10).toFixed(1); };"),
     ('where the bodies are heading is said on every path', "if (pathKey !== 'moon') return '';", "if (pathKey === 'none') return '';"),
     ('the paragraph above the sentence is not there', 'src="print-1958-above.png"', 'src="print-1958-below.png"'),
     ('the figure of 1958 is not there', 'href="fig9-1958.png"', 'href="fig8-1958.png"'),
     ('a cross is missing from the figure', 'id="f9-mine2"', 'id="f9-mein2"'),
     ('the first chart ties its dots to the thermometer', "draw($('chart1'), first, 'standard', false);", "draw($('chart1'), first, 'standard', true);"),
     ('every path names the temperature at the worst moment', "A.tied = function (pathKey) { return pathKey === 'steep'; };", "A.tied = function (pathKey) { return true; };"),
     ('the steep path is not tied to the thermometer', "draw($('chart2'), r, st.air, A.tied(st.path));", "draw($('chart2'), r, st.air, false);"),
     ('the live part opens on the pair of the page\'s top', "var st = { path: 'steep', b1: 60, b2: 600, air: 'standard' }", "var st = { path: 'orbit', b1: 60, b2: 600, air: 'standard' }"),
     ('the description is the first draft\'s', 'two paragraphs and a figure of a report of 1958 that answer it', 'a sentence printed in 1958'),
     ('the wave is not named', 'His curve is a wave:', 'His curve is a line:'),
     ('his curve of figure 20 is given another figure', '<span id="his20">8.5</span>', '<span id="his20">8.3</span>'),
     ('his printed 10 g is given as 12', 'his text gives 10 g where the number is 0.31', 'his text gives 12 g where the number is 0.31'),
     ('the program\'s overshoot is given as his', 'each stops coming down in one pass at %s' % N9['R55_OVER_FP60'], 'each stops coming down in one pass at 0.06'),
     ('the dated correction is gone', 'Corrected on 8 December 2026, in the evening.', 'A note.'),
     ('the capsules are laid on the figure in the usual g', 'id="f9-page60" data-g="%s"' % N9['C9_PAGE60H'], 'id="f9-page60" data-g="%s"' % N9['C9_PAGE60']),
     ('a dotted line runs past its figure', "Math.max(x + 6, M - 2 - wlab - 4);", "M;"),
     ('a capsule is missing from the figure', 'id="f9-page60" data-g=', 'id="f9-page600x" data-g='),
     ('a figure of his machine is wrong in the key', '(%s, %s, %s, ' % (N9['C9_OLD1D0'], N9['C9_OLD1D1'], N9['C9_OLD1D2']), '(%s, %s, %s, ' % (N9['C9_OLD1D0'], N9['C9_OLD1D1'], '7.2')),
     ('the warning about the scale is gone', '<p class="note" id="scale2">Mind the scale across', '<p class="note" id="scale3">Mind the scale across'),
     ('the labels do not say which line is which', 'The first body (the blue line):', 'The first body:'),
     ('his machine and the program are said to differ by less', '%s g apart at most (%s in 100), with his' % (N9['C9_GAPH_MAX'], N9['C9_OFFH_MAX0']), '0.4 g apart at most (5 in 100), with his'),
     ('"lighter" and "heavier" change places', "(B1 < B2) === firstHarder ? 'lighter' : 'heavier'", "(B1 < B2) === firstHarder ? 'heavier' : 'lighter'"),
     ('"times as hard" begins at 30 in 100', "return +d >= 50 ? who +", "return +d >= 30 ? who +"),
     ('temperatures are rounded down', "var c = Math.floor(T - 273.15 + 0.5);", "var c = Math.floor(T - 273.15);"),
     ('the even air is said to be colder', 'A.TEVEN = A.G0 * M0 * 7200.0 / RSTAR;', 'A.TEVEN = A.G0 * M0 * 7000.0 / RSTAR;'),
     ('a body left in mid-air is not said', "return x.why === 'the ground' ? '' : 'The body of '", "return true ? '' : 'The body of '"),
     ('heights are rounded down', 'A.km = function (h) { return String(Math.round(h / 1000)); };', 'A.km = function (h) { return String(Math.floor(h / 1000)); };'),
     ('a g has one place', 'A.g2 = function (x) { return (Math.round(x * 100 + 1e-9) / 100).toFixed(2); };', 'A.g2 = function (x) { return (Math.round(x * 100 + 1e-9) / 100).toFixed(1); };'),
     ('the answer shows before the guess', '<div id="part1" hidden>', '<div id="part1">'),
     ('the verdict\'s place shows before the guess', '<p class="verdict" id="verdict1" hidden></p>', '<p class="verdict" id="verdict1"></p>'),
     ('the guesses stay open', 'bs[i].disabled = true;', 'bs[i].disabled = false;'),
     ('a dot stands beside its worst moment', "svg.appendChild(el('circle', { cx: x, cy: y, r: 4.5,", "svg.appendChild(el('circle', { cx: x + 3, cy: y, r: 4.5,"),
     ('a dot stands half a pixel above its worst moment', "svg.appendChild(el('circle', { cx: x, cy: y, r: 4.5,", "svg.appendChild(el('circle', { cx: x, cy: y - 0.5, r: 4.5,"),
     ('the even air gets the real air\'s thermometer', "XT(A.airT(airKey, hk * 1000) - 273.15)", "XT(A.airT('standard', hk * 1000) - 273.15)"),
     ('the thermometer is drawn past 86 km', "htop = airKey === 'even' ? TOP : 86;", "htop = airKey === 'even' ? TOP : 100;"),
     ('the figures stand beside their dots, where a line can cross them', "var txt = el('text', { x: M - 2, y: y + 3.5 + nudge, 'text-anchor': 'end',", "var txt = el('text', { x: x + 46, y: y - 6, 'text-anchor': 'end',"),
     ('two figures that stand close are not moved apart', "nudge = gap > 0.01 && gap < 13 ? (13 - gap) / 2 * (y < yo ? -1 : 1) : 0;", "nudge = 0;"),
     ('the scale leaves no room for the figures', "gx = Math.ceil(gmax * 1.32 / step) * step;", "gx = Math.ceil(gmax * 1.05 / step) * step;"),
     ('a label lacks its unit', "id: svg.id + '-val' + k2 }, A.g2(r[k2].peak) + ' g'); svg.appendChild(txt);", "id: svg.id + '-val' + k2 }, A.g2(r[k2].peak)); svg.appendChild(txt);"),
     ('the two lines of words change places', "document.createTextNode(A.sayBody(names[k], r[k], airKey, tie))", "document.createTextNode(A.sayBody(names[k], r[1 - k], airKey, tie))"),
     ('a finger reads the wrong height', "yv = (ev.clientY - q.top) * 236 / q.height", "yv = (ev.clientY - q.top) * 220 / q.height"),
     ('the hairline stays at the ground', "$(svg.id + '-hair').setAttribute('y1', Y(h));", "$(svg.id + '-hair').setAttribute('y1', Y(0));"),
     ('an old reading stays under a new fall', "$('read2').textContent = 'Touch the chart to read both off at one height.'; $('read2').removeAttribute('data-h');", "$('read2').removeAttribute('data-h');"),
     ('a noted fall is in the wrong air', "['orbit', 60, 600, 'even', 'The same two from orbit, in air that thins evenly']", "['orbit', 60, 600, 'standard', 'The same two from orbit, in air that thins evenly']"),
     ('a noted fall leaves the chart where it was', "second(); $('room2').scrollIntoView({ block: 'center' }); }); });", "second(); }); });"),
     ('the print is not there', 'src="print-1958-same.png"', 'src="print-1985-same.png"'),
     ('the description does not end with its last words', 'written by an AI; reviewed by no person.">', 'written by an AI.">'),
     ('a fold is missing its name', '<details id="f-not">', '<details id="f-nicht">'),
     ('two figures of a flight change places', '<td>34.14</td><td>32.89</td>', '<td>32.89</td><td>34.14</td>'),
     ('a flight is hidden', '<tr><td>PAET, 1971</td>', '<tr hidden><td>PAET, 1971</td>'),
     ('the first screen is too long', 'the other is ten times as heavy for its size.', 'the other is ten times as heavy for its size, which is to say that for every square metre of the face that it turns to the air on its way down it carries ten times as many kilograms; think of a hollow ball of thin metal beside a solid one of the same width, or of a kite beside a cannon ball, or of a leaf beside a stone, each pair let go at the same place and at the same speed and in the same direction, far above the highest clouds, where the air is still too thin to be felt.'),
     ('the foot does not say who wrote it', 'An AI wrote this and no person has reviewed it. <span id="whole">', 'A person has reviewed it. <span id="whole">'),
     ('the buttons are low', 'min-height:2.75rem;cursor:pointer', 'min-height:2rem;cursor:pointer'),
     ('the sum in even air is made in the real air', "var even = A.pair('orbit', 60, 600, 'even');", "var even = A.pair('orbit', 60, 600, 'standard');"),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('the air\'s button is not marked', "press($('airs'), 'data-a', st.air);", "press($('airs'), 'data-a', 'standard');"),
     ('the second chart has no sentence for a reader that cannot see it', "$('chart2').setAttribute('aria-label', A.sayPair(", "$('chart2').setAttribute('aria-labelx', A.sayPair("),
     ('a worst moment\'s temperature is always the real air\'s', "c = A.airT(airKey, r[k2].hPeak) - 273.15;", "c = A.airT('standard', r[k2].hPeak) - 273.15;"),
     ('a figure of the rule is ten times too large', 'within 0.05 in 100 of the rule', 'within 0.5 in 100 of the rule'),
     ('a line of a chart runs off its panel', "dd += (first ? 'M' : 'L') + X(tr[i][4]).toFixed(1)", "dd += (first ? 'M' : 'L') + X(1.4 * tr[i][4]).toFixed(1)"),
     ('the page is too wide for a phone', '.room{min-height:14.6rem}', '.room{min-height:14.6rem;min-width:30rem}')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-capsules.js', f], capture_output=True, text=True, env=env, timeout=900); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
# the unbroken ones: the page as built; with a comment; with steps half as long (the figures must not move)
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>')), ('with steps half as long', t.replace('var dt = Math.min(1.0, 50.0 / Math.max(1.0, Math.abs(v * Math.sin(gam))), 0.002 * v / Math.max(a, 1e-9));', 'var dt = 0.5 * Math.min(1.0, 50.0 / Math.max(1.0, Math.abs(v * Math.sin(gam))), 0.002 * v / Math.max(a, 1e-9));'))]
assert C[2][1] != t and C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0; allowed = 3 if draft else 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > allowed; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED') and 'no mark of an unwritten part' not in l), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == allowed; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
