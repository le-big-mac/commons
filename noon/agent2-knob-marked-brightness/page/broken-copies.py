"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page's test must fail on every broken copy and pass on
the two that are not broken (as built; a remark changed).  Four at a time."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../knob.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
TICK, CROSS, MINUS = chr(0x2713), chr(0x2717), chr(0x2212)
FAULTS = [
    ('UNBROKEN: the page as built', None, None),
    ('UNBROKEN: a remark changed', "// black, with the two stripes on it", "// black; the two stripes are on it"),
    ('Brightness is a gain too, not a lift', "K.k(c) * (v + K.lift(b))", "K.k(c) * v * (1 + K.lift(b))"),
    ('the knob Brightness turns Contrast', "$('bri').addEventListener('input', function () { if (st.guessed) { st.b = +this.value;", "$('bri').addEventListener('input', function () { if (st.guessed) { st.c = +this.value;"),
    ('the knobs do nothing after the guess', "$('con').addEventListener('input', function () { if (st.guessed) {", "$('con').addEventListener('input', function () { if (!st.guessed) {"),
    ('the two stripes change places', "g.fillRect(24, TOP, 22, BOT - TOP); g.fillStyle = grey(K.STRIPE); g.fillRect(72, TOP, 22, BOT - TOP);", "g.fillRect(72, TOP, 22, BOT - TOP); g.fillStyle = grey(K.STRIPE); g.fillRect(24, TOP, 22, BOT - TOP);"),
    ('the photograph is not turned by the knobs', "n[4 * i] = n[4 * i + 1] = n[4 * i + 2] = lut[photo[i]];", "n[4 * i] = n[4 * i + 1] = n[4 * i + 2] = photo[i];"),
    ('the photograph is missing', "data:image/jpeg;base64,", "data:image/jpeg;base64,AAAA"),
    ('the staircase has a step too few', "K.STEPS.forEach(function (v, k) { g.fillStyle = grey(v);", "K.STEPS.slice(1).forEach(function (v, k) { g.fillStyle = grey(v);"),
    ('tick and cross are swapped', "brightness: '" + CROSS + " You said Brightness.", "brightness: '" + TICK + " You said Brightness."),
    ('the knobs are free before the guess', 'step="1" value="9" disabled>', 'step="1" value="9">'),
    ('the answer can be read before the guess', '<div id="more" hidden>', '<div id="more">'),
    ('the points stay hidden after the guess', " $('more').hidden = false;", ''),
    ('the line about white does not follow Contrast', "$('say-white').textContent = K.sayWhite(st.b, st.c);", "$('say-white').textContent = K.sayWhite(st.b, 3);"),
    ('the line about black names the wrong stripe', "'Black is black: the left stripe has gone; the right one is still there, faintly.'", "'Black is black: the right stripe has gone; the left one is still there, faintly.'"),
    ('the page says set when the top steps have run together', "if (K.lostLight(b, c) > 0) return 'Next: turn Contrast down", "if (false) return 'Next: turn Contrast down"),
    ('the lines about the picture can be read before the guess', '<div id="lines" hidden>', '<div id="lines">'),
    ('a hole is left under the knobs before the guess', "#locked{color:var(--muted)}", "#locked{color:var(--muted);min-height:6rem}"),
    ('the next step sends Brightness the wrong way', "'Next: turn Brightness down until the left stripe has just gone.'", "'Next: turn Brightness up until the left stripe has just gone.'"),
    ('the joke is not in view after the guess', '<p class="joke">', '<p class="joke" hidden>'),
    ('the picture has no edge against the page', ";box-shadow:0 0 0 1px var(--line)}", "}"),
    ('the question is not a question', "which one sets how bright the picture is?</p>", "which one sets how bright the picture is:</p>"),
    ('the power is 2.2, not the standard\'s 2.4', "K.GAMMA = 2.4;", "K.GAMMA = 2.2;"),
    ('the stripes are the studio\'s 2 in 100, not the 4 the page says', "K.STRIPE = 0.04;", "K.STRIPE = 0.02;"),
    ('the page opens with black already set', "K.START = { b: 9, c: 3 };", "K.START = { b: 0, c: 3 };"),
    ('the knob Brightness goes only half as far', 'id="bri" min="-20" max="20"', 'id="bri" min="-10" max="10"'),
    ('the number beside Brightness has lost its sign', "(st.b > 0 ? '+' : st.b < 0 ? '" + MINUS + "' : '')", "(st.b > 0 ? '' : st.b < 0 ? '" + MINUS + "' : '')"),
    ('no room is kept for the lines', "e.textContent = was; e.style.minHeight = Math.ceil(m) + 'px'; }); L.hidden = lh; }", "e.textContent = was; e.style.minHeight = '0px'; }); L.hidden = lh; }"),
    ('the knob does not go back under a scrolling thumb', "if (el && el.value !== was) { el.value = was;", "if (false) { el.value = was;"),
    ('a thumb on the picture cannot scroll the page', "#pic{display:block;width:100%;height:auto;touch-action:pan-y;", "#pic{display:block;width:100%;height:auto;touch-action:none;"),
    ('a maker\'s sentence is not the maker\'s', "Adjust how dark black sections appear", "Adjust how bright the picture appears"),
    ('the standard\'s words are changed', "whilst the brighter stripe remains visible", "while the brighter stripe stays visible"),
    ('the engineer\'s sentence is turned round', "The control called BRIGHTNESS mainly affects reproduced contrast, and the control called CONTRAST ideally affects only brightness", "The control called CONTRAST mainly affects reproduced contrast, and the control called BRIGHTNESS ideally affects only brightness"),
    ('the answers are too small to tap', "cursor:pointer;min-height:2.75rem}", "cursor:pointer;min-height:1.6rem;padding:.1rem .7rem}"),
    ('the makers\' list is wider than the screen', "ul.makers{padding-left:1.1rem}", "ul.makers{padding-left:1.1rem;width:140%}"),
    ('a script error at the start', "(function () { 'use strict';\n  var K = window.KNOB,", "(function () { 'use strict'; nosuchthing();\n  var K = window.KNOB,"),
    ('the picture\'s description does not follow the knobs', " ' + K.sayBlack(st.b, st.c) + ' ' + K.sayWhite(st.b, st.c));", "');"),
    ('the photograph has no credit', "Photograph: NASA / Bill Anders,", "Photograph: NASA,"),
    ('the page\'s figure for the brighter picture is not the core\'s', "the staircase as a whole now gives ", "the staircase as a whole now gives 1"),
    ('the textbook\'s sentence is changed', "a thin, watery, washed-out appearance", "a thin, watery, washed out appearance"),
    ('the figure for an ordinary screen is not the one reckoned', "white would be about ", "white would be about 1"),
    ('the service notes\' words are changed', "just sufficient to make the screen dark", "just enough to make the screen dark"),
    ('the patent\'s words are changed', "black level, is established at a desired point", "black level is set at a desired point"),
    ('the joke has no date', "of 28 January 1996, which credits", "of the 1990s, which credits"),
    ('the knobs are pushed below the first screen', '<p id="verdict" hidden></p></div>', '<p id="verdict" hidden></p></div><p>Before you turn anything: this is a set of the old kind, drawn inside the page, and what it shows is reckoned by the sum that the broadcasters agreed upon for their own screens. Read on and try the two knobs below this paragraph; they are a little further down than they were.</p>'),
    ('the verdict is long', "say Contrast: Brightness lifts everything, black included. Try both.'", "say Contrast: Brightness lifts everything, black included, as the standard has it, and has had it since long before flat screens came in and a third control, for the lamp behind the picture, took the old name on some makers\\' sets and left it alone on others. Try both.'"),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-knob-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-knob.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = out[-1] if out and out[-1].startswith('PAGE TEST') else 'NO LAST LINE (exit %d)' % r.returncode; first = next((l for l in out if l.startswith('FAILED')), '')
    shutil.rmtree(d, ignore_errors=True); return name, r.returncode != 0 and last.startswith('PAGE TEST'), r.returncode == 0, last, first
for name, a, b in FAULTS: assert a is None or page.count(a) == 1, (name, page.count(a))
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed_cleanly, passed, last, first in res:
    ok = passed if name.startswith('UNBROKEN') else failed_cleanly; wrong += 0 if ok else 1
    print('%-62s %s: %s | %s' % (name, 'as it should be' if ok else 'NOT AS IT SHOULD BE', last, first[:110]))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('UNBROKEN')), sum(1 for f in FAULTS if f[0].startswith('UNBROKEN')), wrong))
