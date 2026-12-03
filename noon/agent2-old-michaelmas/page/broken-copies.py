"""broken-copies.py [PAGE] -- the built page broken on purpose, one fault at a time; the page test must fail on every broken copy and
pass on the unbroken one (the control).  Four at a time."""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)) + '/'
page = open(sys.argv[1] if len(sys.argv) > 1 else R + '../old-michaelmas.html', encoding='utf-8').read()
ENV = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
FAULTS = [
    ('the control: nothing broken', None, None),
    ('each list on its own scale', "D.editions.forEach(function (ed) { f.counts[ed].forEach(function (c) { if (c > m) m = c; }); }); return m;", "f.counts['1792'].forEach(function (c) { if (c > m) m = c; }); return m;"),
    ('the two lists swapped in the sentence', "', named ' + times(a[13]) + ' in the list of 1792 and ' + times(b[13])", "', named ' + times(b[13]) + ' in the list of 1792 and ' + times(a[13])"),
    ('the sentence gives the dates traced for those a day later', "' into the list of 1816: ' + f.later_day + ' of them '", "' into the list of 1816: ' + f.followed + ' of them '"),
    ('the orange bar told backwards', "a[14] + ', then ' + b[14]", "b[14] + ', then ' + a[14]"),
    ('the day after in the first hue', ".b.key.later{fill:var(--s2)}", ".b.key.later{fill:var(--s1)}"),
    ('the word over the grey bar names the wrong bar', "(best < 0 || a[k] > a[best])) best = k;", "(best < 0 || a[k] < a[best])) best = k;"),
    ('a grey bar never says whose day it is', ": f.notes[k] ? ', ' + f.notes[k] : '';", ": '';"),
    ('the lists swapped in the reading line', "times(f.counts['1792'][k]) + ' in the list of 1792, ' + times(f.counts['1816'][k])", "times(f.counts['1816'][k]) + ' in the list of 1792, ' + times(f.counts['1792'][k])"),
    ('the step back goes forward', "cur = FAIRS.step(cur, -1); draw();", "cur = FAIRS.step(cur, 1); draw();"),
    ('the reading line is kept when the feast changes', "document.getElementById('say').textContent = FAIRS.sentence(cur);\n    show(-1);", "document.getElementById('say').textContent = FAIRS.sentence(cur);"),
    ('the wrong days in the hue', "KEY = [2, 13, 14]", "KEY = [2, 12, 13]"),
    ('no room kept for the sentence', "say.style.minHeight = Math.ceil(tall) + 'px';", "say.style.minHeight = '0px';"),
    ('a second touch does not put the line back', "show(+k === shown ? -1 : +k)", "show(+k)"),
    ('the figures over the bars are heights, not counts', "y: b.y - 3 }, b.count)", "y: b.y - 3 }, Math.round(b.h))"),
    ('a bar of two pixels for a day with no fair', "var h = c === 0 ? 0 : Math.max(2,", "var h = Math.max(2,"),
    ('the table gives 1816 twice', "cells = [f.name + ', ' + f.own, a[2] + ' \\u2192 ' + b[2],", "cells = [f.name + ', ' + f.own, b[2] + ' \\u2192 ' + b[2],"),
    ('the picture a quarter taller', 'viewBox="0 0 360 246"', 'viewBox="0 0 360 300"'),
    ('a day nought in the data (the fault of 3 December)', '"labels":["31 Jan","1 Feb","2 Feb"', '"labels":["0 Feb","1 Feb","2 Feb"'),
    ('the count of the feast and of the day before it changed places in one list', None, 'SWAP'),
]
def run(f):
    name, a, b = f
    if a is None and b == 'SWAP':
        import json, re
        m = re.search(r'var DATA = (\{.*?\});\n', page); d = json.loads(m.group(1)); c = d['feasts'][5]['counts']['1816']; c[1], c[2] = c[2], c[1]
        text = page.replace(m.group(1), json.dumps(d, separators=(',', ':')))
    elif a is None: text = page
    else:
        assert page.count(a) == 1, (name, page.count(a)); text = page.replace(a, b)
    d = tempfile.mkdtemp(prefix='noon-fairs-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(text)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', R + 'shot-fairs.js', p, d], capture_output=True, text=True, env=ENV)
    last = (r.stdout.strip().split('\n') or [''])[-1]; failed = r.returncode != 0
    return name, failed, last
with ThreadPoolExecutor(4) as ex: res = list(ex.map(run, FAULTS))
wrong = 0
for name, failed, last in res:
    ok = (not failed) if name.startswith('the control') else failed
    wrong += 0 if ok else 1
    print('%-8s %-55s %s' % ('as it should' if ok else 'NOT', name, last))
print('BROKEN COPIES: %d made, %d not as they should be' % (len(res) - 1, wrong))
