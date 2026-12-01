"""broken-copies.py DATA.json -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-nights.js; the unbroken page must pass."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); data = os.path.abspath(sys.argv[1])
src = open(os.path.join(HERE, '..', 'nights.html'), encoding='utf-8').read()
FAULTS = [
    ('control: the page unbroken', []),
    ('the cut for "more than a quarter blue" is at a fifth in the page', [('if (R[i][2] > 250) k++;', 'if (R[i][2] > 200) k++;')]),
    ('the room of the note is taken away', 'ROOM'),
    ('a word of the title changed', [('How blue is a painted night?</h1>', 'How blue is a painted evening?</h1>')]),
    ('the link goes to the next item', [("return 'https://www.wikidata.org/wiki/Q' + at(g, idx).item[0];", "return 'https://www.wikidata.org/wiki/Q' + (at(g, idx).item[0] + 1);")]),
    ('the description loses its last words', [('reviewed by no person.', 'reviewed by a person.')]),
    ('the mark frames the first stripe of the row, whatever is chosen', [('var q = stripe(g, a.p, a.i), box =', 'var q = stripe(g, a.p, 0), box =')]),
    ('the step button forward steps two', [('idx += 1; show(); } });', 'idx += 2; show(); } });')]),
    ('the line under the picture does not change with the group', [(" $('capg').textContent = N.caption(g);", '')]),
    ('a change of group goes to the head of the row, not to the same place', [('idx = N.place(g, a.p, a.i); show();', 'idx = N.first(g, a.p); show();')]),
    ('a touch on a stripe picks its right-hand neighbour', [('Math.floor((x - ML) / ((W - ML - MR) / n))', 'Math.ceil((x - ML) / ((W - ML - MR) / n))')]),
    ('the stripes are not drawn again when the group changes', [("if (drawn !== g) { $('scene').innerHTML = N.stripes(g); drawn = g; }", "if (drawn !== g) { drawn = g; }")]),
]
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
os.makedirs(os.path.join(HERE, 'broken'), exist_ok=True); bad = 0
for k, (name, edits) in enumerate(FAULTS):
    t = src
    if edits == 'ROOM':
        t2 = re.sub(r'(\.say2\{font-size:\.9rem;color:var\(--ink\);margin:0 0 \.5rem;min-height:)[0-9.]+em\}', r'\g<1>0}', t); assert t2 != t; t = t2
        t2 = re.sub(r'@media \(min-width:\d+px\)\{\.say2\{min-height:[0-9.]+em\}\}\n?', '', t); assert t2 != t; t = t2
    else:
        for a, b in edits:
            assert t.count(a) == 1, 'not once in the page: ' + a; t = t.replace(a, b)
    p = os.path.join(HERE, '..', 'broken-copy-%d.html' % k); open(p, 'w', encoding='utf-8').write(t)
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-nights.js'), p, data, os.path.join(HERE, 'broken', str(k))], env=env, capture_output=True, text=True)
    last = [l for l in r.stdout.splitlines() if l.startswith('PAGE TEST')]; first = [l for l in r.stdout.splitlines() if l.startswith('FAILED') or l.startswith('STOPPED')]
    ok = ((r.returncode != 0) == bool(edits))
    if not ok: bad += 1
    print(('as it should be' if ok else 'NOT AS IT SHOULD BE') + ' | ' + name + ' | ' + (last[-1] if last else 'no last line') + (' | first: ' + first[0][:140] if first else ''), flush=True)
    os.remove(p)
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
