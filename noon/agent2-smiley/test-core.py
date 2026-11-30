"""core.js against exact arithmetic, for EVERY state the page can reach (the settings are finite).
For each face (m, c) and each line (h, s): the polynomial f(x, h + s x) with rational coefficients;
its real roots of odd multiplicity are crossings, of even multiplicity touches (square-free parts, then
Sturm's count, both exact in sympy).  Compared with what core.js counted in floating point.
Usage: test-core.py STATES.txt [FACES]   (FACES: how many faces to do, default all)"""
import sys, json, os
import sympy as sp
here = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(here, 'settings.json')))
x = sp.symbols('x')
rows = [l.split() for l in open(sys.argv[1]) if l.strip()]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
F, a, b = sp.Integer(S['F']), sp.Integer(S['a']), sp.Integer(S['b'])
n = 0; bad = 0; tally = {}; touching = 0; faces = []
for m_, c_, h_, s_, nc, nt in rows:
    if (m_, c_) not in faces:
        if limit is not None and len(faces) >= limit:
            break
        faces.append((m_, c_))
    m, c, h, s = [sp.Rational(v) for v in (m_, c_, h_, s_)]
    y = h + s * x
    r2 = x * x + y * y
    p = sp.Poly(sp.expand((r2 - F) * ((r2 - 25) ** 2 + c * (y - m) * (y - a) * (y - b))), x)
    cross = 0; touch = 0
    for fac, mult in p.sqf_list()[1]:
        k = int(fac.count_roots())
        if mult % 2: cross += k
        else: touch += k
    n += 1
    tally[cross] = tally.get(cross, 0) + 1
    touching += (touch > 0)
    if (cross, touch) != (int(nc), int(nt)):
        bad += 1
        if bad <= 12:
            print('DIFFERENT: m %s c %s h %s s %s: exact %d crossings %d touches, core.js %s and %s' % (m_, c_, h_, s_, cross, touch, nc, nt))
print('%d states of %d faces compared; %d different' % (n, len(faces), bad))
print('crossings, how many states: ' + ', '.join('%d: %d' % (k, tally[k]) for k in sorted(tally)))
print('states where the line touches without crossing somewhere: %d' % touching)
print('the most crossings of any state: %d' % max(tally))
sys.exit(1 if bad else 0)
