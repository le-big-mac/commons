"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page's test must fail on every broken copy and pass on the
two that are not broken (as built; a remark changed).  Four at a time."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../ruler.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
Q = chr(0x2019)
FAULTS = [
    ('UNBROKEN: the page as built', None, None),
    ('UNBROKEN: a remark changed', "// the island: the 8 km walk as its outline", "// the island, with the 8 km walk as its outline"),
    ('the verdict has the two countries the wrong way round', "(pick === 'ESP' ? 'right ' + up + ', wrong ' + down :", "(pick === 'FIN' ? 'right ' + up + ', wrong ' + down :"),
    ('the verdict gives the wide opening\'s figures for the narrow one', "R = A.DATA.rulers, fine = 0, wide = 14, p = A.c(pick)", "R = A.DATA.rulers, fine = 2, wide = 14, p = A.c(pick)"),
    ('the dividers are free before the guess', '<div id="tool" hidden>', '<div id="tool">'),
    ('the points can be read before the guess', '<div id="more" hidden>', '<div id="more">'),
    ('the points stay hidden after the guess', " $('more').hidden = false;", ''),
    ('the question stays after the guess', "st.guessed = code; $('guess').hidden = true;", "st.guessed = code;"),
    ('the slider does not move the picture', "cur.setAttribute('points', w.pts ? A.path(k) : A.path(8));", ""),
    ('the picture draws the walk of another opening', "cur.setAttribute('points', w.pts ? A.path(k) : A.path(8));", "cur.setAttribute('points', w.pts ? A.path(Math.min(20, k + 2)) : A.path(8));"),
    ('the opening is not drawn to scale', "len = D.rulers[k] * D.gb.pxkm", "len = D.rulers[k] * D.gb.pxkm * 2"),
    ('the sentence on Great Britain does not follow the slider', "$('say-gb').textContent = A.sayGB(k);", "$('say-gb').textContent = A.sayGB(14);"),
    ('the sum for Great Britain cannot be done again', "make ' + A.km(Math.round(w.steps * r + w.rem))", "make ' + A.km(Math.round(w.steps * r))"),
    ('the bars do not follow the slider', "bw = A.bar(a, b, k)", "bw = A.bar(a, b, 0)"),
    ('the bars are each as long as the other', "return [a.L[k] / top, b.L[k] / top];", "return [a.L[k] / top, a.L[k] / top];"),
    ('the second country\'s figure is the first\'s', "$('bk-b').textContent = A.km(b.L[k]);", "$('bk-b').textContent = A.km(a.L[k]);"),
    ('the sentence on the pair says the shorter is the longer', "A.s((x > y ? a : b).name) + ' is ' + t + ' times ' + A.s((x > y ? b : a).name)", "A.s((x > y ? b : a).name) + ' is ' + t + ' times ' + A.s((x > y ? a : b).name)"),
    ('the second list does not change the second country', "$('cb').addEventListener('change', function () { st.b = $('cb').value; place(); room(); });", "$('cb').addEventListener('change', function () { place(); room(); });"),
    ('the lists\' sentence gives the WRI\'s figure as the Factbook\'s', "World Factbook prints ' + A.km(a.fb) + ' for ' + a.name + ' and '", "World Factbook prints ' + A.km(a.wri) + ' for ' + a.name + ' and '"),
    ('a country\'s figure is not the study\'s', '"code":"ESP","name":"Spain","L":[6019,', '"code":"ESP","name":"Spain","L":[9019,'),
    ('a country\'s implied opening is not the study\'s', '"fb":19924,"wri":133312,"imp":77.1', '"fb":19924,"wri":133312,"imp":17.1'),
    ('Great Britain\'s steps are not the study\'s', '{"steps":52,"rem":52.0,', '{"steps":25,"rem":52.0,'),
    ('the slider opens elsewhere', "A.START = 7;", "A.START = 4;"),
    ('the slider has an opening that was not measured so', "A.STEPS = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20];", "A.STEPS = [0, 2, 4, 6, 8, 10, 12, 13, 16, 18, 20];"),
    ('no room is kept for the sentences', "e.textContent = was; e.style.minHeight = Math.ceil(m) + 'px'; }); }", "e.textContent = was; e.style.minHeight = '0px'; }); }"),
    ('the chart\'s dots stand in one upright line', "t = el('circle', { cx: X(rows[i].imp), cy: y, r: 4,", "t = el('circle', { cx: X(8), cy: y, r: 4,"),
    ('the chart\'s scale is not even', "[0.5, 2, 8, 32, 128, 512].forEach(function (v) { x = X(v);", "[0.5, 2, 8, 32, 128, 512].forEach(function (v) { x = X(v) + (v === 32 ? 9 : 0);"),
    ('the chart is not in the order of the openings', "return A.chartX(p.imp) - A.chartX(q.imp) || (p.name < q.name ? -1 : 1); });", "return (p.name < q.name ? -1 : 1); });"),
    ('the chart lacks its last row', "for (i = 0; i < rows.length; i++) { y = TOP + i * RH + RH / 2;", "for (i = 0; i < rows.length - 1; i++) { y = TOP + i * RH + RH / 2;"),
    ('a tap on the chart does nothing', "$('chart').addEventListener('click', function (ev) { choose(under(ev)); });", ""),
    ('a row\'s sentence is another row\'s', "$('say-row').textContent = A.sayRow(rows[i]); }", "$('say-row').textContent = A.sayRow(rows[0]); }"),
    ('more than one row is marked', "m.setAttribute('opacity', j === i ? 1 : 0);", "m.setAttribute('opacity', j >= i ? 1 : 0);"),
    ('the arrow keys do nothing on the chart', "var d = ev.key === 'ArrowDown' ? 1 : ev.key === 'ArrowUp' ? -1 : 0;", "var d = 0;"),
    ('a thumb on the slider moves the dividers as it scrolls', "if (el && el.value !== was) { el.value = was;", "if (false) { el.value = was;"),
    ('a thumb on the picture cannot scroll the page', "#pic,#chart{display:block;width:100%;height:auto;touch-action:pan-y;", "#pic,#chart{display:block;width:100%;height:auto;touch-action:none;"),
    ('Mandelbrot\'s words are changed', "To speak of a length for such figures is usually meaningless", "To speak of the length of such figures is usually meaningless"),
    ('the yearbook\'s words are changed', "coastline measurements were made from small-scale maps, and the coastline was generalized", "coastline measurements were made from small-scale maps and were generalized"),
    ('a count in the page\'s words is not the study\'s', "for 136 of 152 countries its figure is within a tenth", "for 146 of 152 countries its figure is within a tenth"),
    ('the spread of the openings is not the study\'s', "the middle half lie between 2.8 and 22 km", "the middle half lie between 2.8 and 12 km"),
    ('the Factbook\'s figure for a country is changed in the words', "Italy&rsquo;s coast (7,600 km) is longer than Chile&rsquo;s (6,435)", "Italy&rsquo;s coast (7,600 km) is longer than Chile&rsquo;s (6,345)"),
    ('the sheet\'s score is not the study\'s', "Thirteen of the twenty held", "Fifteen of the twenty held"),
    ('the lead gives the answer away', "print one number for each country. Which has", "print one number for each country, though the length of a coast depends on the ruler. Which has"),
    ('the island is not named in the picture', "'Great Britain (main island)'", "''"),
    ('the page does not say that a dot takes up more than the ruler', "So no single dot is to be trusted far. ", ""),
    ('what the checker found is left out of the fold', "A checker then found that my first account made too much of the dots above", "A checker read my first account of the dots above"),
    ('the line that calls the figures arithmetic is gone', "They are not surveys of the coasts.</p>", "</p>"),
    ('the failed lines of the sheet are not counted', " of the twenty held and seven failed.", " of the twenty held."),
    ('the answers are too small for a thumb', "min-height:2.75rem}button{cursor:pointer}", "min-height:1.6rem;padding:.1rem .7rem}button{cursor:pointer}"),
    ('the picture is wider than the screen', "#pic,#chart{display:block;width:100%;", "#pic,#chart{display:block;width:130%;"),
    ('a script error at the start', "(function () { 'use strict';\n  var A = window.COAST,", "(function () { 'use strict'; nosuchthing();\n  var A = window.COAST,"),
    ('the question is pushed below the first screen', '<div id="q">', '<p>Before you answer: the length of a coast is not a thing that can be looked up, as the height of a mountain can; every figure that anybody prints for it was got by somebody stepping, or by a program adding, at some fineness that the figure does not carry with it, and two figures for one coast can differ by ten times and both be honest work. Keep that in mind as you read on, and do not be put off by the lists.</p><p>One more thing before the question: the countries below are as one public map draws them, with all their islands, and the shoreline is one survey of the whole world made in the last century; another survey would give other figures, and nobody has checked my cutting of the shore into countries but me.</p><div id="q">'),
    ('the page does not lead to the write-up', '<a href="README.md">write-up</a>', 'write-up'),
    ('the page hides that an AI wrote it', 'An AI wrote this and no person has reviewed it.</p>', 'Reviewed.</p>'),
]
def run(f):
    name, a, b = f
    if a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-coast-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-coast.js', p, d], capture_output=True, text=True, env=ENV)
    out = r.stdout.strip().split('\n'); last = out[-1] if out and out[-1].startswith('PAGE TEST') else 'NO LAST LINE (exit %d)' % r.returncode; first = next((l for l in out if l.startswith('FAILED')), '')
    shutil.rmtree(d, ignore_errors=True); return name, r.returncode != 0 and last.startswith('PAGE TEST'), r.returncode == 0, last, first
odd = [(name, page.count(a)) for name, a, b in FAULTS if a is not None and page.count(a) != 1]; assert not odd, odd          # every fault's text stands exactly once in the page
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed_cleanly, passed, last, first in res:
    ok = passed if name.startswith('UNBROKEN') else failed_cleanly; wrong += 0 if ok else 1
    print('%-62s %s: %s | %s' % (name, 'as it should be' if ok else 'NOT AS IT SHOULD BE', last, first[:110]))
print('BROKEN COPIES: %d made besides the %d that are not broken, %d not as they should be' % (sum(1 for f in FAULTS if not f[0].startswith('UNBROKEN')), sum(1 for f in FAULTS if f[0].startswith('UNBROKEN')), wrong))
