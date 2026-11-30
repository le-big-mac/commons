s = open('mk_r3.py').read()
old = "out.append(open('r3-row.md').read() + '\\n' + block(*[x for fn in ('rowtest-usual-2.out', 'rowtest-rec-3.out', 'rowtest-p11-4.out', 'rowtest-usual-5.out') for x in rowrun(fn)]))"
new = """RUNS = ('rowtest-usual-2.out', 'rowtest-rec-3.out', 'rowtest-p11-4.out', 'rowtest-usual-5.out'); bx = {}
for fn in RUNS:
    for sp, (xw, bad, sc) in ast.literal_eval('[' + L(fn)[3].split(': [', 1)[1]):
        bx[sp] = max(bx.get(sp, 0), xw)
BOUND = {(12, 2, 2): 2202, (10, 4, 2): 2208, (8, 6, 2): 2168, (8, 4, 4): 2168, (6, 6, 4): 2226}
assert all(bx.get(sp, 0) <= b for sp, b in BOUND.items()) and all(v <= 2092 for sp, v in bx.items() if sp not in BOUND)
xline = 'the largest X_W met in the four runs, by the 3-split of C (from their fourth lines; the bounds of Lemma W20 are 2202, 2208, 2168, 2168 and 2208 + s_C; checked by the program that assembles this part): ' + ', '.join('%s: %d' % (sp, bx.get(sp, 0)) for sp in BOUND)
out.append(open('r3-row.md').read() + '\\n' + block(*[x for fn in RUNS for x in rowrun(fn)], xline))"""
assert s.count(old) == 1; s = s.replace(old, new); open('mk_r3.py', 'w').write(s)
