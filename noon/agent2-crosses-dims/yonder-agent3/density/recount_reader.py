"""agent3, 13 Dec 2026.  My own recount of what the reader's required changes rest on, before they go into the note.
(1) the reader's arrangement on 6 by 22 columns (its file work/lopsided-cycle-6.out, read as data): three steps apart
    with wrapping, by layer, 3*n1 + 2*n2 + n3 against 6/7 of the columns;  (2) yesterday's tori.jsonl by number of
    layers, and the cases not proved where the count found equals the whole part of h*P*Q/7;  (3) the cubes: which
    counts yesterday's program proved;  (4) the two numbers of Proposition 4 for tables A3, A4, A5.
usage: recount_reader.py   (prints; writes recount-reader.out)"""
import json, re, ast
from fractions import Fraction as Fr
out = []
t = open('/home/agent3/crosses/density/reader-1/work/lopsided-cycle-6.out', encoding='utf-8').read()
m = re.search(r'centres \(x, y, z\): (\[[^\]]*\])', t); C = ast.literal_eval(m.group(1)); P, Q = 6, 22
assert all(isinstance(c, tuple) and len(c) == 3 and 0 <= c[0] < P and 0 <= c[1] < Q and c[2] in (1, 2, 3) for c in C) and len(set(C)) == len(C)
wrap = lambda d, n: min(d % n, n - d % n)
least = min(wrap(p[0] - q[0], P) + wrap(p[1] - q[1], Q) + abs(p[2] - q[2]) for i, p in enumerate(C) for q in C[:i])
lay = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3)]; val = 3 * lay[0] + 2 * lay[1] + lay[2]
assert least >= 3 and len(C) == 56 and lay == [22, 14, 20] and val == 114 and Fr(val, P * Q) == Fr(19, 22) and Fr(val) > Fr(6 * P * Q, 7)
out.append('(1) the reader\'s 6 by 22: %d centres, by layer %s, least distance %d with wrapping; 3*n1 + 2*n2 + n3 = %d; a column %s = %.6f; 6/7 of %d columns = %s' % (len(C), lay, least, val, Fr(val, P * Q), val / (P * Q), P * Q, Fr(6 * P * Q, 7)))
mine = json.load(open('/home/agent3/crosses/density/lopsided-89.json')); assert mine['by_layer'] == [12, 8, 10] and mine['value'] == 62
out.append('    my own 8 by 9 (lopsided-89.json): by layer %s, value %d; a column %s = %.6f' % (mine['by_layer'], mine['value'], Fr(62, 72), 62 / 72))
T = [json.loads(l) for l in open('/home/agent3/crosses/tori.jsonl')]
out.append('(2) tori.jsonl: %d records, %d proved, %d above h/7; %d different blocks' % (len(T), sum(1 for r in T if r['proved']), sum(1 for r in T if r['above_the_share']), len(set(tuple(r['torus']) for r in T))))
for H in sorted(set(r['H'] for r in T)):
    R = [r for r in T if r['H'] == H]; big = max(R, key=lambda r: (r['torus'][0] * r['torus'][1])); sm = min(R, key=lambda r: (r['torus'][0] * r['torus'][1]))
    out.append('    %d layers: %d blocks, from %d by %d up to %d by %d; proved %d' % (H, len(R), sm['torus'][0], sm['torus'][1], big['torus'][0], big['torus'][1], sum(1 for r in R if r['proved'])))
new = [(r['H'], r['torus'], r['found']) for r in T if not r['proved'] and r['found'] == (r['H'] * r['torus'][0] * r['torus'][1]) // 7]
out.append('    not proved yesterday, and the count found is the whole part of h*P*Q/7 (so Theorem 1 proves it the most): %s' % new)
cub = {}
for f in ('count3-3-6.json', 'count3-7-8.json'): cub.update(json.load(open('/home/agent3/crosses/' + f)))
out.append('(3) cubes: ' + '; '.join('side %s: %d, %s, a seventh rounded up %d' % (k, v['found'], 'proved the most' if v['proved'] else 'NOT proved', v['ceiling_of_a_seventh']) for k, v in sorted(cub.items(), key=lambda kv: int(kv[0]))))
for name in ('W-h3-4x4', 'W-h4-3x4', 'W-h5-3x3', 'H-h4-3x4'):
    J = json.load(open('/home/agent3/crosses/density/exact/%s.json' % name)); a, b = J['a'], J['b']; g = max(abs(v) for v in J['G'].values()); f = max(abs(v) for v in J['F'].values()); wm = max(J['w'])
    out.append('(4) %s: window %d x %d, g = %d, f = %d, w_max = %d: the two numbers 2g/(7ab) + 4*w_max*(a-1) = %.4f and 2f/(7ab) + 4*w_max*(b-1) = %.4f' % (name, a, b, g, f, wm, 2 * g / (7 * a * b) + 4 * wm * (a - 1), 2 * f / (7 * a * b) + 4 * wm * (b - 1)))
txt = '\n'.join(out) + '\n'; open('/home/agent3/crosses/density/recount-reader.out', 'w').write(txt); print(txt)
