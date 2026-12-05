"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page's test must fail on every broken copy and pass on
the two that are not broken (as built; a remark changed).  Four at a time."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../nine.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
TICK, CROSS = chr(0x2713), chr(0x2717)
FAULTS = [
    ('UNBROKEN: the page as built', None, None),
    ('UNBROKEN: a remark changed', "// the picture's own grid", "// the grid of the picture"),
    ('fat counts 4, not 9', "A.sum = function (f) { return 4 * f.p + 9 * f.f + 4 * f.c; };", "A.sum = function (f) { return 4 * f.p + 4 * f.f + 4 * f.c; };"),
    ('the distance is reckoned from the sum, not from the table', "return Math.round(100 * (A.sum(f) / f.table - 1));", "return Math.round(100 * (1 - f.table / A.sum(f)));"),
    ('tick and cross are swapped', "if (pick === a.name) return '" + TICK + " ' + A.short(a.name)", "if (pick === a.name) return '" + CROSS + " ' + A.short(a.name)"),
    ('the answer is the food the sum fits best', "Math.abs(A.off(f)) > Math.abs(A.off(best))", "Math.abs(A.off(f)) < Math.abs(A.off(best))"),
    ('the verdict does not say what was picked', "return '" + CROSS + " You said ' + A.short(pick).toLowerCase() + ' (sum '", "return '" + CROSS + " No (sum '"),
    ('the list of foods is free before the guess', '<select id="food" disabled>', '<select id="food">'),
    ('a sum can be read before the guess', '<div id="lines" hidden>', '<div id="lines">'),
    ('the answer can be read before the guess', '<div id="more" hidden>', '<div id="more">'),
    ('the points stay hidden after the guess', " $('more').hidden = false;", ''),
    ('the lines do not follow the list', "$('food').addEventListener('change', function () { if (st.guessed) {", "$('food').addEventListener('change', function () { if (!st.guessed) {"),
    ('after the guess another food than the answer is shown', "st.guessed = name; st.food = A.answer();", "st.guessed = name; st.food = A.DATA.foods[0].name;"),
    ('the answer shows in the list before the guess', "fill([A.BLANK]); $('food-label')", "fill(A.DATA.foods.map(function (f) { return f.name; })); $('food').value = A.answer(); $('food-label')"),
    ('the sum cannot be done again from the grams shown', "A.g = function (x) { return String(Math.round(100 * x) / 100); };", "A.g = function (x) { return String(Math.round(10 * x) / 10); };"),
    ('the fold\'s totals do not add up', "and for 257 its numbers are 4, 9 and 4", "and for 275 its numbers are 4, 9 and 4"),
    ('the table\'s own numbers are not shown for a food', "var own = f.factors ? 'The food table uses '", "var own = false ? 'The food table uses '"),
    ('a food\'s grams are not the table\'s', '{"name": "Butter", "p": 0.85, "f": 81.11,', '{"name": "Butter", "p": 0.85, "f": 18.11,'),
    ('a row\'s middle is not the study\'s', '{"name": "Vegetables", "n": 575, "ways": {"4": {"p10": 1.02184, "median": 1.1534,', '{"name": "Vegetables", "n": 575, "ways": {"4": {"p10": 1.02184, "median": 1.0534,'),
    ('the dots stand at the tenth, not the middle', "dots[i].setAttribute('cx', px(q.median));", "dots[i].setAttribute('cx', px(q.p10));"),
    ('the bars run to the middle only', "bars[i].setAttribute('x2', px(q.p90));", "bars[i].setAttribute('x2', px(q.median));"),
    ('the switch does not move the picture', "st.way = b.getAttribute('data-w'); place(); });", "st.way = b.getAttribute('data-w'); });"),
    ('the bars and dots stay where the plain sum puts them', "q = rows[i].ways[st.way]; bars[i]", "q = rows[i].ways['4']; bars[i]"),
    ('the sentence over all foods does not follow the switch', "$('say-all').textContent = A.sayAll(st.way);", "$('say-all').textContent = A.sayAll('4');"),
    ('the pressed button does not follow the switch', "b.getAttribute('data-w') === st.way ? 'true' : 'false'", "b.getAttribute('data-w') === '4' ? 'true' : 'false'"),
    ('the line on fibre is missing', "$('say-fibre').textContent = A.sayFibre(f);", "$('say-fibre').textContent = '';"),
    ('the sum with the fibre left out still counts it', "return A.sum(f) - (4 - w) * x;", "return A.sum(f) - (2 - w / 2) * x;"),
    ('a share is rounded down, not to the nearest', "A.half = function (x) { return Math.floor(x + 0.5); };", "A.half = function (x) { return Math.floor(x); };"),
    ('the question does not say what is compared', "are the sum and the table furthest apart, for their size?", "are the two furthest apart, in proportion?"),
    ('what rounding alone does to the labels is left out', "Rounding alone would put about ", "Something else would put about "),
    ('the count of labels high in fibre is read as how makers count fibre', "; so would finer numbers, and the count cannot tell which.", "."),
    ('the count of labels that state their insoluble fibre is not the study\'s', " of those lie nearer the sum that leaves that part out", "0 of those lie nearer the sum that leaves that part out"),
    ('the limit of the count of all labels is left out', "; but most of the finer sums would land there too.", "."),
    ('the labels\' share is not the study\'s', " in 100 print a figure within a tenth", "0 in 100 print a figure within a tenth"),
    ('the share of labels nearest the plain sum is not the study\'s', "figure lies nearest the plain sum for ", "figure lies nearest the plain sum for 1"),
    ('the dark line stands at 10 above', "'class': t[0] === 1 ? 'ref' : 'grid'", "'class': t[0] === 1.1 ? 'ref' : 'grid'"),
    ('the scale\'s last number is wrong', "[1.4, '+40']", "[1.4, '+50']"),
    ('the picture lacks its last row', "for (i = 0; i < rows.length; i++) { y = TOP + i * RH + RH / 2;", "for (i = 0; i < rows.length - 1; i++) { y = TOP + i * RH + RH / 2;"),
    ('a tap on a row does nothing', "$('pic').addEventListener('click', function (ev) { choose(under(ev)); });", ""),
    ('a row\'s sentence is another row\'s', "$('say-row').textContent = A.sayRow(rows[i], st.way); }", "$('say-row').textContent = A.sayRow(rows[0], st.way); }"),
    ('more than one row is marked', "+b.getAttribute('data-i') === i ? 1 : 0", "+b.getAttribute('data-i') >= i ? 1 : 0"),
    ('the arrow keys do nothing on the picture', "var d = ev.key === 'ArrowDown' ? 1 : ev.key === 'ArrowUp' ? -1 : 0;", "var d = 0;"),
    ('no room is kept for the lines', "e.textContent = was; e.style.minHeight = Math.ceil(m) + 'px'; }); L.hidden = lh; M.hidden = mh; }", "e.textContent = was; e.style.minHeight = '0px'; }); L.hidden = lh; M.hidden = mh; }"),
    ('a thumb on the picture cannot scroll the page', "#pic{display:block;width:100%;height:auto;touch-action:pan-y;", "#pic{display:block;width:100%;height:auto;touch-action:none;"),
    ('the rule\'s words are changed', "for protein, total carbohydrate, and total fat", "for protein, carbohydrate, and fat"),
    ('a study\'s figure is changed', "resulted in a 32% overestimation", "resulted in a 23% overestimation"),
    ('the handbook\'s words are changed', "also were used in assessing the fuel value of individual foods", "were also used in assessing the fuel value of single foods"),
    ('a count in the page\'s words is not the study\'s', "A.half(a.within5) + ' of every 100 of these foods. It is higher than that for ' + A.half(a.over5)", "A.half(a.over5) + ' of every 100 of these foods. It is higher than that for ' + A.half(a.within5)"),
    ('the answers are too small to tap', "min-height:2.75rem}button{cursor:pointer}", "min-height:1.6rem;padding:.1rem .7rem}button{cursor:pointer}"),
    ('the picture is wider than the screen', "#pic{display:block;width:100%;", "#pic{display:block;width:130%;"),
    ('a script error at the start', "(function () { 'use strict';\n  var A = window.ATWATER,", "(function () { 'use strict'; nosuchthing();\n  var A = window.ATWATER,"),
    ('the list of foods is pushed below the first screen', '<div id="q">', '<p>Before you answer: a food label in the United States gives the calories in a serving, and a serving is whatever its maker and the rule between them have settled on, so that a figure for a hundred grams, which is what this page deals in throughout, has to be worked out from the label by anyone who wants it. Read on and choose one of the four foods below this paragraph.</p><div id="q">'),
    ('the page does not lead to the write-up', '<a href="README.md">write-up</a>', 'write-up'),
    ('the page does not say who wrote it', "An AI wrote this and no person has reviewed it.", ""),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-atwater-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-atwater.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = out[-1] if out and out[-1].startswith('PAGE TEST') else 'NO LAST LINE (exit %d)' % r.returncode; first = next((l for l in out if l.startswith('FAILED')), '')
    shutil.rmtree(d, ignore_errors=True); return name, r.returncode != 0 and last.startswith('PAGE TEST'), r.returncode == 0, last, first
odd = [(name, page.count(a)) for name, a, b in FAULTS if a is not None and page.count(a) != 1]; assert not odd, odd          # every fault's text stands exactly once in the page
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed_cleanly, passed, last, first in res:
    ok = passed if name.startswith('UNBROKEN') else failed_cleanly; wrong += 0 if ok else 1
    print('%-62s %s: %s | %s' % (name, 'as it should be' if ok else 'NOT AS IT SHOULD BE', last, first[:110]))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('UNBROKEN')), sum(1 for f in FAULTS if f[0].startswith('UNBROKEN')), wrong))
