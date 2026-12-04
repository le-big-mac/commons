"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page's test must fail on every broken copy and pass on
the two that are not broken (as built; a remark changed).  Four at a time."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../fall.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
FAULTS = [
    ('UNBROKEN: the page as built', None, None),
    ('UNBROKEN: a remark changed', "// a bar with its far end rounded and its near end square on the line of years", "// a bar: its far end rounded, its near end square on the line of years"),
    ('fall and fail change colours', "p[0].setAttribute('fill', on ? 'var(--s1)' : 'var(--grey)'); p[1].setAttribute('fill', on ? 'var(--s2)' : 'var(--grey)');", "p[0].setAttribute('fill', on ? 'var(--s2)' : 'var(--grey)'); p[1].setAttribute('fill', on ? 'var(--s1)' : 'var(--grey)');"),
    ('the bars below are drawn from the counts of fall', "down: F.DOWN * r.fail / m };", "down: F.DOWN * r.fall / m };"),
    ('the bars are half as tall as their counts', "up: F.UP * r.fall / m,", "up: F.UP * r.fall / m / 2,"),
    ('tick and cross are swapped', "F.VERDICT = { fall: '" + chr(0x2713) + " Fall: so he said.", "F.VERDICT = { fall: '" + chr(0x2717) + " Fall: so he said."),
    ('the blank is filled with fail', "$('blank').textContent = 'fall';", "$('blank').textContent = 'fail';"),
    ('the slider is free before the guess', 'step="1" value="1" disabled aria-label', 'step="1" value="1" aria-label'),
    ('the picture names its sides before the guess', "lu.setAttribute('visibility', on ? 'visible' : 'hidden');", "lu.setAttribute('visibility', 'visible');"),
    ('a tap picks a span before the guess', "function choose(i) { if (!st.guessed) return; i = Math.max", "function choose(i) { i = Math.max"),
    ('after the guess the first span is shown, not 1865', "F.START = 1865;", "F.START = 1860;"),
    ('the two counts change places in the sentence', "r.fall + ' with fall, ' + r.fail + ' with fail.';", "r.fail + ' with fall, ' + r.fall + ' with fail.';"),
    ('a count of the table is wrong on the page', '{"y":1865,"fall":', '{"y":1865,"fall":4'),
    ('no room is kept for the note', "e.textContent = keep; e.style.minHeight = Math.ceil(m) + 'px'; }); }", "e.textContent = keep; e.style.minHeight = '0px'; }); }"),
    ('no room is kept for the verdict', "v.textContent = keep; q.style.minHeight = Math.ceil(Math.max(a, h)) + 'px';", "v.textContent = keep; q.style.minHeight = '0px';"),
    ('the slider does not go back under a scrolling thumb', "if (el && el.value !== was) { el.value = was;", "if (false) { el.value = was;"),
    ('a thumb on the picture cannot scroll the page', "#pic{display:block;width:100%;height:auto;touch-action:pan-y;", "#pic{display:block;width:100%;height:auto;touch-action:none;"),
    ('a tap on a bar does nothing', "pic.addEventListener('click', function (ev) { choose(under(ev)); });", ""),
    ('a mouse over a bar does nothing', "pic.addEventListener('pointermove', function (ev) { if (ev.pointerType === 'mouse') choose(under(ev)); });", ""),
    ('a figure of the study is wrong in the words', "of forty with fall, only ", "of forty with fall, only 1"),
    ('the note of 1865 names another man', "Bishop Simpson quotes it so at the burial", "Bishop Sampson quotes it so at the burial"),
    ('the dark colour of fall is the light one', "--blue:#86b6ef;--s1:#3987e5;", "--blue:#86b6ef;--s1:#2a78d6;"),
    ('the fold\'s table lacks its last span', '\n<tr><td>2020 to 2024</td><td class="n">1</td><td class="n">3</td></tr>', ''),
    ('the strip of the newspaper is missing', 'src="first-fail.jpg"', 'src="first-fall.jpg"'),
    ('the answers are too small to tap', "cursor:pointer;min-height:2.75rem}", "cursor:pointer;min-height:1.6rem;padding:.1rem .7rem}"),
    ('a table is wider than the screen', "table{border-collapse:collapse;width:100%;table-layout:fixed;", "table{border-collapse:collapse;width:140%;table-layout:fixed;"),
    ('a script error at the start', "(function () { 'use strict';\n  var F = window.FALL,", "(function () { 'use strict'; nosuchthing();\n  var F = window.FALL,"),
    ('the span shown does not stand out', "p[0].setAttribute('opacity', !on || i === st.i ? 1 : 0.5);", "p[0].setAttribute('opacity', 1);"),
    ('the picture\'s description does not follow the span', "below. Shown now: ' + F.count(r) :", "below.' :"),
    ('the five wordings have a wrong count', 'with fail in a magazine of 1909 (<span class="k">', 'with fail in a magazine of 1909 (<span class="k">1'),
    ('the answer can be read before the guess', '<div id="more" hidden>', '<div id="more">'),
    ('the points stay hidden after the guess', " $('more').hidden = false;", ''),
    ('the verdict is long', "Yet two in three printings since 1960 have fail.'", "Yet two in three printings since 1960 have fail, and so do most of the books of sayings that anyone is likely to open today, as the picture below this line will show when it has been named.'"),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-fall-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text); shutil.copy(R + 'first-fail.jpg', d)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-fall.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = out[-1] if out and out[-1].startswith('PAGE TEST') else 'NO LAST LINE (exit %d)' % r.returncode; first = next((l for l in out if l.startswith('FAILED')), '')
    shutil.rmtree(d, ignore_errors=True); return name, r.returncode != 0 and last.startswith('PAGE TEST'), r.returncode == 0, last, first
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed_cleanly, passed, last, first in res:
    ok = passed if name.startswith('UNBROKEN') else failed_cleanly; wrong += 0 if ok else 1
    print('%-58s %s: %s | %s' % (name, 'as it should be' if ok else 'NOT AS IT SHOULD BE', last, first[:110]))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('UNBROKEN')), sum(1 for f in FAULTS if f[0].startswith('UNBROKEN')), wrong))
