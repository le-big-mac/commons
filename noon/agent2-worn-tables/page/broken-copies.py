"""broken-copies.py DATA.json -- make a few broken copies of the built page and print what the page test says of each.
A check that cannot fail is no check: each copy below must be FAILED by shot-wear.js; the unbroken page must pass."""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); data = os.path.abspath(sys.argv[1])
src = open(os.path.join(HERE, '..', 'worn-tables.html'), encoding='utf-8').read()
FAULTS = [
    ('control: the page unbroken', []),
    ('a copy counts as lighter toward the end when its slope is ABOVE nought', [('if (R[i][4] < 0) k++; return k; }', 'if (R[i][4] > 0) k++; return k; }')]),
    ('the room of the note is taken away', 'ROOM'),
    ('a word of the title changed', [('wear out faster?</h1>', 'wear out sooner?</h1>')]),
    ('the link goes to the next copy', [("return 'https://archive.org/details/' + rows(g)[i][0];", "return 'https://archive.org/details/' + rows(g)[Math.min(i + 1, count(g) - 1)][0];")]),
    ('the description loses its last words', [('reviewed by no person.', 'reviewed by a person.')]),
    ('the mark frames the strip below the chosen one', [("box = ' x=\"1\" y=\"' + (rowY(g, i) - 1.5)", "box = ' x=\"1\" y=\"' + (rowY(g, i + 1) - 1.5)")]),
    ('the step button forward steps two', [('idx += 1; show(); } });', 'idx += 2; show(); } });')]),
    ('the line under the picture does not change with the group', [(" $('capg').textContent = N.caption(g);", '')]),
    ('a change of group keeps the place in the list instead of opening on the first copy', [('g = ng; idx = 0; show();', 'g = ng; idx = Math.min(idx, N.count(g) - 1); show();')]),
    ('a touch on a strip picks the strip below it', [("function hit(g, y) { var i = Math.floor((y - MT) / rh(g));", "function hit(g, y) { var i = Math.ceil((y - MT) / rh(g));")]),
    ('the strips are not drawn again when the group changes', [("if (drawn !== g) { $('scene').innerHTML = N.stripes(g); drawn = g; }", "if (drawn !== g) { drawn = g; }")]),
    ('a cell twice as dark as its page', [("var t = Math.max(0, Math.min(1, d / FULL))", "var t = Math.max(0, Math.min(1, 2 * d / FULL))")]),
    ('the grade is said lighter where it is darker', [("(gr > 0 ? ' units darker' : ' units lighter')", "(gr > 0 ? ' units lighter' : ' units darker')")]),
    ('the shown grade is rounded twice (first to hundredths)', [("var a = Math.floor(Math.abs(t) / 100 + 0.5);", "var a = Math.floor(Math.floor(Math.abs(t) / 10 + 0.5) / 10 + 0.5);")]),
    ('Toronto\'s copies are counted as California\'s', [("if (R[i][8] === u) { n++; if (R[i][4] < 0) k++; }", "if ((R[i][8] === 2 ? 1 : R[i][8]) === u) { n++; if (R[i][4] < 0) k++; }")]),
    ('the strips run from the end of the table to its head', [("function px(place) { return ML + place / 999 * (W - ML - MR); }", "function px(place) { return ML + (999 - place) / 999 * (W - ML - MR); }")]),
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
    r = subprocess.run(['timeout', '-k', '10', '900', 'node', os.path.join(HERE, 'shot-wear.js'), p, data, os.path.join(HERE, 'broken', str(k))], env=env, capture_output=True, text=True)
    last = [l for l in r.stdout.splitlines() if l.startswith('PAGE TEST')]; first = [l for l in r.stdout.splitlines() if l.startswith('FAILED') or l.startswith('STOPPED')]
    ok = ((r.returncode != 0) == bool(edits))
    if not ok: bad += 1
    print(('as it should be' if ok else 'NOT AS IT SHOULD BE') + ' | ' + name + ' | ' + (last[-1] if last else 'no last line') + (' | first: ' + first[0][:140] if first else ''), flush=True)
    os.remove(p)
print('BROKEN COPIES: %d made, %d not as they should be' % (len(FAULTS), bad))
