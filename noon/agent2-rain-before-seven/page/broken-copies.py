"""broken-copies.py -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-rain.js; the unbroken page must pass."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'rain-before-seven.html'), encoding='utf-8').read()
FAULTS = [
    ('control: the page unbroken', []),
    ('shares are rounded down, not to the nearest', [('return nd[0] ? Math.floor((200 * nd[1] + nd[0]) / (2 * nd[0])) : null; }', 'return nd[0] ? Math.floor(100 * nd[1] / nd[0]) : null; }')]),
    ('the later hour is one hour too late', [('function later(h, wait) { return (h + wait - 1) % 24 + 1; }', 'function later(h, wait) { return (h + wait) % 24 + 1; }')]),
    ('"any drop" shows the other country\'s record', [("function rec(c, q) { return [['uk', 'ub'], ['de', 'tr']][c][q]; }", "function rec(c, q) { return [['uk', 'tr'], ['de', 'ub']][c][q]; }")]),
    ('the second slider is not listened to', [("$('wait').addEventListener('input', function () { st.wait = Number($('wait').value); show(); });", "")]),
    ('the season buttons do nothing', [("if (t.getAttribute('data-s') !== null) { st.s = Number(t.getAttribute('data-s')); show(); }", "if (t.getAttribute('data-s') !== null) { show(); }")]),
    ('a slider is not put back after a scrolling thumb', [("document.addEventListener('pointercancel', function () { if (el && el.value !== was) {", "document.addEventListener('pointercancel', function () { if (false) {")]),
    ('the room of the line under the picture is taken away', 'ROOM'),
    ('a word of the lead changed', [('about three times in five. That is', 'about three times in four. That is')]),
    ('the description loses its last words', [('reviewed by no person.', 'reviewed by a person.')]),
    ('the chosen bar is not marked', [(".bar.on{fill:var(--on)}", ".bar.on{fill:var(--bar)}")]),
    ('a pointer over a bar chooses it', [("if (k !== hov) { hov = k; tip(); } });", "if (k !== hov) { hov = k; st.h = k; show(); } });")]),
    ('the table does not follow the wait', [("var rows = C.table(st.rec, st.s, st.wait), tb", "var rows = C.table(st.rec, st.s, 4), tb")]),
]
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
os.makedirs(os.path.join(HERE, 'broken'), exist_ok=True); bad = 0; jobs = []
for k, (name, edits) in enumerate(FAULTS):
    t = src
    if edits == 'ROOM':
        t2 = re.sub(r'(\.say2\{font-size:\.9rem;margin:\.1rem 0 \.4rem;min-height:)[0-9.]+em\}', r'\g<1>0}', t); assert t2 != t; t = re.sub(r'@media \(min-width:\d+px\)\{\.say2\{min-height:[0-9.]+em\}\}\n?', '', t2)
    else:
        for a, b in edits: assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    p = os.path.join(HERE, 'broken', 'copy-%02d.html' % k); open(p, 'w', encoding='utf-8').write(t); jobs.append((k, name, edits, p))
AT_ONCE = 4                                                            # four copies are tested at a time, each by its own run of the page test
for i in range(0, len(jobs), AT_ONCE):
    batch = [(j, subprocess.Popen(['nice', '-n', '15', 'timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-rain.js'), j[3], os.path.join(HERE, 'broken', 'shots-%02d' % j[0])], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)) for j in jobs[i:i + AT_ONCE]]
    for (k, name, edits, p), pr in batch:
        out = pr.communicate()[0]; last = [l for l in out.strip().split('\n') if l.startswith('PAGE TEST')][-1] if 'PAGE TEST' in out else 'no tally'; first = next((l for l in out.split('\n') if l.startswith('FAILED')), '')
        passed = pr.returncode == 0; ok = passed if not edits else not passed; bad += not ok
        print('%s | %s | %s | first: %s' % ('as it should be' if ok else 'NOT as it should be', name, last, first[:120]), flush=True)
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
