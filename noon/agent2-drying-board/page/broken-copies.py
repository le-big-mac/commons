"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page test must fail on every broken copy and
pass on the two controls (nothing broken; a comment changed).  Four at a time."""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../bend.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
FAULTS = [
    ('the control: nothing broken', None, None),
    ('the control: a comment changed', "// keep the whole board on the log: if a corner would pass the bark,", "// keep all of the board on the log: if a corner would pass the bark,"),
    ('the fan opens instead of closing', "function factor(r, t) { return (1 - t) / (1 - r); }", "function factor(r, t) { return (1 - r) / (1 - t); }"),
    ('the angle factor of 2003', "function factor(r, t) { return (1 - t) / (1 - r); }", "function factor(r, t) { return 1 - t + r; }"),
    ('no shrinking towards the centre', "var R = Math.sqrt(x * x + y * y) * (1 - r), a = thc", "var R = Math.sqrt(x * x + y * y), a = thc"),
    ('shrinking starts at a moisture of 28', "var FSP = 30, LOG = 215", "var FSP = 28, LOG = 215"),
    ('oak\'s tangential figure wrong', "{ name: 'Southern red oak', r: 4.7, t: 11.3 }", "{ name: 'Southern red oak', r: 4.7, t: 11.8 }"),
    ('a heated room at 9 per cent', "{ mc: 8, name: 'a heated room'", "{ mc: 9, name: 'a heated room'"),
    ('teak and redcedar change places', "{ name: 'Western redcedar', r: 2.4, t: 5.0 },\n    { name: 'Teak', r: 2.5, t: 5.8 }", "{ name: 'Teak', r: 2.5, t: 5.8 },\n    { name: 'Western redcedar', r: 2.4, t: 5.0 }"),
    ('narrower and thinner swapped in the sentence', "': the board gets ' + one(m.narrower) + ' mm narrower and ' + one(m.thinner) + ' mm thinner'", "': the board gets ' + one(m.thinner) + ' mm narrower and ' + one(m.narrower) + ' mm thinner'"),
    ('the hollow of the wrong face', "hollow: offChord(farB >= farA ? b : a), hollowNear", "hollow: offChord(farB >= farA ? a : b), hollowNear"),
    ('the slice\'s gap halved', "function gap(r, t) { return 360 * (1 - factor(r, t)); }", "function gap(r, t) { return 180 * (1 - factor(r, t)); }"),
    ('the slice drawn without its gap', "a = thc + (-Math.PI + 2 * Math.PI * i / n) * k; pts.push", "a = thc + (-Math.PI + 2 * Math.PI * i / n); pts.push"),
    ('a board on the centre is not split', "function holdsCentre(cx, cy, turned) { var h = halves(turned); return Math.abs(cx) < h[0] && Math.abs(cy) < h[1]; }", "function holdsCentre(cx, cy, turned) { return false; }"),
    ('the board is never turned', "function halves(turned) { return turned ? [T / 2, W / 2] : [W / 2, T / 2]; }", "function halves(turned) { return [W / 2, T / 2]; }"),
    ('the board can leave the log', "    if (fits(cx, cy, turned)) return [cx, cy];\n    var lo = 0, hi = 1, i, mid;", "    return [cx, cy];\n    var lo = 0, hi = 1, i, mid;"),
    ('tick and cross swapped', "(bark ? '✓ Right: its edges curl up, towards the bark. ' : '✗ No: its edges curl up, towards the bark. ') + HINT;", "(bark ? '✗ No: its edges curl up, towards the bark. ' : '✓ Right: its edges curl up, towards the bark. ') + HINT;"),
    ('the board is dry before the guess', "var st = { wood: 0, dry: 1, cx: 0, cy: 60, turned: false, slice: false, guessed: false, moved: false, amount: 0 };", "var st = { wood: 0, dry: 1, cx: 0, cy: 60, turned: false, slice: false, guessed: false, moved: false, amount: 1 };"),
    ('no waiting for the guess: the wood can be chosen at once', '<select id="wood" disabled></select>', '<select id="wood"></select>'),
    ('the drying stops short', "if (u >= 1) st.amount = 1; draw();", "if (u >= 1) st.amount = 0.9; draw();"),
    ('the arrow keys move five', "ArrowLeft: [-10, 0], ArrowRight: [10, 0]", "ArrowLeft: [-5, 0], ArrowRight: [5, 0]"),
    ('a drag moves the board half as far', "put(s[0] - held[0], s[1] - held[1]); });", "put(st.cx + (s[0] - held[0] - st.cx) / 2, st.cy + (s[1] - held[1] - st.cy) / 2); });"),
    ('a tap on the log does nothing', "if (s[0] * s[0] + s[1] * s[1] <= (WARP.LOG + 2) * (WARP.LOG + 2)) put(s[0], s[1]); });", "});"),
    ('no room kept for the sentence', "say.textContent = keep; say.style.minHeight = Math.ceil(tall) + 'px';", "say.textContent = keep; say.style.minHeight = '0px';"),
    ('no room kept where the answers were', "ask.style.display = wasAsk; q.style.minHeight = Math.ceil(hq) + 'px';", "ask.style.display = wasAsk; q.style.minHeight = '0px';"),
    ('the marked dryness does not follow', "b.setAttribute('aria-pressed', String(+b.getAttribute('data-i') === st.dry));", "b.setAttribute('aria-pressed', String(+b.getAttribute('data-i') === 1));"),
    ('the word for the blue outline stays in the slice', "st.amount > 0 && !st.slice ? 'blue: dried' : ''", "st.amount > 0 ? 'blue: dried' : ''"),
    ('a standing figure changed', "has the median 1.02; by board", "has the median 1.20; by board"),
    ('the description without its last words', "(an AI model made by Anthropic); reviewed by no person.\">", "(an AI model made by Anthropic).\">"),
    ('a small button', "min-height:2.75rem;min-width:2.75rem;touch-action:manipulation", "min-height:2.2rem;min-width:2.75rem;touch-action:manipulation"),
    ('the judging line stays after the board has moved', "if (st.guessed && st.moved) verdict.textContent = st.slice ? HINT_SLICE : HINT;", "if (st.guessed && st.moved && st.slice) verdict.textContent = HINT_SLICE;"),
    ('the fan does not close', "after: [moved(a[0], a[1], r, t, thc), moved(b[0], b[1], r, t, thc)], open: open };", "after: [a, b], open: open };"),
    ('the fan is drawn where it has no width', "fanShown = fn.open >= 20; }", "fanShown = true; }"),
    ('the fan is not named in the picture', "document.getElementById('c-fan').textContent = fanShown ? 'the fan closing' : '';", "document.getElementById('c-fan').textContent = '';"),
    ('the lead still asks for a guess after it', "document.getElementById('lead-q').textContent = 'You guessed:';", "document.getElementById('lead-q').textContent = 'Guess which way it bends:';"),
    ('the picture jumps when the lead changes', "lead.style.minHeight = Math.ceil(lead.getBoundingClientRect().height) + 'px'; document.getElementById('lead-q').textContent = 'You guessed:';", "document.getElementById('lead-q').textContent = '';"),
    ('the thickness at the edges again', "for (i = 0; i <= n; i++) thick += dist(a[i], b[i]) / (n + 1);", "thick = (dist(a[0], b[0]) + dist(a[n], b[n])) / 2;"),
    ('the bend told as towards the centre', "' mm, its edges towards the bark.';", "' mm, its edges towards the centre.';"),
    ('the picture at another scale than the board', "var S = 0.8, CX = 180, CY = 178, STEP = 12.5;", "var S = 0.75, CX = 180, CY = 178, STEP = 12.5;"),
    ('the slice without its rim at the bark', "radii.push(rho); radii.push(LOG);", "radii.push(rho);"),
    ('a turned board may stick out of the log', "document.getElementById('turn').addEventListener('click', function () { st.turned = !st.turned; put(st.cx, st.cy); });", "document.getElementById('turn').addEventListener('click', function () { st.turned = !st.turned; st.moved = true; draw(); });"),
    ('the first answer names the centre', '<button id="g-bark">Its edges curl up, towards the bark</button>', '<button id="g-bark">Its edges curl up, towards the centre</button>'),
    ('flat is called bent', "if (m.hollow < 0.5) return head", "if (m.hollow < 0.05) return head"),
    ('a finger going up on the board scrolls the page', "#grab{position:absolute;touch-action:none;", "#grab{position:absolute;touch-action:pan-y;"),
    ('a thumb on the picture does not scroll the page', "margin:0 auto;touch-action:pan-y}", "margin:0 auto;touch-action:none}"),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-bend-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-bend.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = (out or [''])[-1]; failed = r.returncode != 0
    return name, failed, last
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed, last in res:
    ok = (not failed) if name.startswith('the control') else failed
    wrong += 0 if ok else 1
    print('%-12s %-50s %s' % ('as it should' if ok else 'NOT', name, last[:60]))
print('BROKEN COPIES: %d made besides the %d controls, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('the control')), sum(1 for f in FAULTS if f[0].startswith('the control')), wrong))
