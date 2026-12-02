"""broken-copies.py DATA.json -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-crux.js; the unbroken page must pass."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); data = os.path.abspath(sys.argv[1])
src = open(os.path.join(HERE, '..', 'southern-cross.html'), encoding='utf-8').read()
FAULTS = [
    ('control: the page unbroken', []),
    ('the star furthest off is the one LEAST off', [('if (o !== null && o > w) { w = o; kk = KEYS[k]; }', 'if (o !== null && (w < 0 || o < w)) { w = o; kk = KEYS[k]; }')]),
    ('the picture is drawn mirrored', [('function px(p) { return [r2(X0 + p[0] / 10000 * UNIT),', 'function px(p) { return [r2(X0 - p[0] / 10000 * UNIT),')]),
    ('a button shows the flag after it', [("idx = Number(t.getAttribute('data-i')); show();", "idx = Math.min(Number(t.getAttribute('data-i')) + 1, C.count() - 1); show();")]),
    ('the pressed button is not marked', [("b[i].setAttribute('aria-pressed', Number(b[i].getAttribute('data-i')) === idx ? 'true' : 'false');", "b[i].setAttribute('aria-pressed', 'false');")]),
    ('the room of the note is taken away', 'ROOM'),
    ('a word of the title changed', [('Southern Cross right?</h1>', 'Southern Cross wrong?</h1>')]),
    ('the description loses its last words', [('reviewed by no person.', 'reviewed by a person.')]),
    ('a tap on the picture moves to the next flag', [("window.CRUXSTATE = function", "$('pic').addEventListener('click', function () { idx = (idx + 1) % C.count(); show(); });\n  window.CRUXSTATE = function")]),
    ('the stars are grey', [('.star{fill:#fff}', '.star{fill:#999}')]),
    ('offsets are shown ten times too small', [('return v === null ? null : v / 10; }', 'return v === null ? null : v / 100; }')]),
]
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
os.makedirs(os.path.join(HERE, 'broken'), exist_ok=True); bad = 0
for k, (name, edits) in enumerate(FAULTS):
    t = src
    if edits == 'ROOM':
        t2 = re.sub(r'(\.say2\{font-size:\.9rem;color:var\(--ink\);margin:0 0 \.5rem;min-height:)[0-9.]+em\}', r'\g<1>0}', t); assert t2 != t; t = t2
    else:
        for a, b in edits: assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    p = os.path.join(HERE, 'broken', 'copy-%02d.html' % k); open(p, 'w', encoding='utf-8').write(t)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-crux.js'), p, data, os.path.join(HERE, 'broken', 'shots')], capture_output=True, text=True, env=env)
    last = [l for l in r.stdout.strip().split('\n') if l.startswith('PAGE TEST')][-1] if 'PAGE TEST' in r.stdout else 'no tally'; first = next((l for l in r.stdout.split('\n') if l.startswith('FAILED')), '')
    passed = r.returncode == 0; ok = passed if not edits else not passed; bad += not ok
    print('%s | %s | %s | first: %s' % ('as it should be' if ok else 'NOT as it should be', name, last, first[:120]))
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
