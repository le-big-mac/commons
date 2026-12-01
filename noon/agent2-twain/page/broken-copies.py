"""broken-copies.py -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-twain.js; the unbroken page must pass."""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'twain.html'), encoding='utf-8').read()
FAULTS = [
    ('control: the page unbroken', None, None),
    ('the rate in the page is 12 eighths a year, not 11', '8 * L - 11 * n', '8 * L - 12 * n'),
    ('the room of the note is taken away', 'ROOM', 'ROOM'),
    ('a word of the lede changed', 'shrinking river', 'shrinking stream'),
    ('the button for 742 goes to 741', None, 'JOKE'),
    ('the description loses its last words', 'reviewed by no person.', 'reviewed by a person.'),
    ('the button for the river\'s end goes a year short', 'n = TWAIN.gone(L); show();', 'n = TWAIN.gone(L) - 1; show();'),
]
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
os.makedirs(os.path.join(HERE, 'broken'), exist_ok=True)
bad = 0
for k, (name, a, b) in enumerate(FAULTS):
    t = src
    if b == 'JOKE':
        import re
        m = re.search(r"getElementById\('joke'\)[^;]*;", t)
        print('   (joke line: ' + (m.group(0) if m else 'NOT FOUND') + ')')
        n0 = t.count('HIS'); t2 = t.replace('TWAIN.HIS', '(TWAIN.HIS - 1)')
        assert t2 != t, 'no TWAIN.HIS in the page'; t = t2
    elif a == 'ROOM':
        for x, y in [('margin:0 0 .5rem;min-height:4.5em}', 'margin:0 0 .5rem;min-height:0}'), ('@media (min-width:390px){.say2{min-height:3em}}', '')]:
            assert x in t, 'not in the page: ' + x
            t = t.replace(x, y)
    elif a is not None:
        assert a in t, 'not in the page: ' + a
        t = t.replace(a, b)
    p = os.path.join(HERE, '..', 'broken-copy-%d.html' % k)
    open(p, 'w', encoding='utf-8').write(t)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-twain.js'), p, os.path.join(HERE, 'broken', str(k))], env=env, capture_output=True, text=True)
    last = [l for l in r.stdout.splitlines() if l.startswith('PAGE TEST')]
    first = [l for l in r.stdout.splitlines() if l.startswith('FAILED') or l.startswith('STOPPED')]
    failed = r.returncode != 0
    ok = (failed == (a is not None or b is not None))
    if not ok: bad += 1
    print(('as it should be' if ok else 'NOT AS IT SHOULD BE') + ' | ' + name + ' | ' + (last[-1] if last else 'no last line') + (' | first: ' + first[0][:150] if first else ''))
    os.remove(p)
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
