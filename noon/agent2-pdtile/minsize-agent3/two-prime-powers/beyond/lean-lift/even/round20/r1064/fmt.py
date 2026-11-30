r"""R1064: short tables for part 3 from the outputs of the test runs (the whole outputs stay in the files)."""
import re, os, glob
def rd(f): return open(f).read() if os.path.exists(f) else ''
# (1) the named trees
out = ['| tree (named in `t_iii.py`) | modulus | III° | case | Lemma A | Lemma A⁺ | outside F_0 | S′ | N′ |', '|---|---|---|---|---|---|---|---|---|']
L = rd('t_iii-named-2.out').split('\n')
for i, l in enumerate(L):
    m = re.match(r"(.*): Z_(\d+) \[", l)
    if m and i + 1 < len(L):
        d = L[i + 1]
        g = re.search(r"III0 (\d+)  case (.+?) bound (\d+) \| out (\d+) S' (\d+) N' (\d+) \| X: split \(([^)]*)\) j (\d+) O (\d+) O\* (\d+) II (\d+) N' (\d+) \| Y: split \(([^)]*)\) j (\d+) O (\d+) at v (\[[^\]]*\]) Z>= (\d+)", d)
        if not g: continue
        iii, case, bnd, o, sp, npr, xs, jx, ox, oxs, iix, npx, ys, jy, oy, vy, zg = g.groups()
        if case.startswith('C2a'):
            plus = 6 * (2 * (252 + int(npx)) + int(zg) * int(oxs) + min(2, int(zg)) * int(npx))
        else: plus = int(bnd)
        out.append('| %s | Z_%s | %s | %s | %s | %d | %s | %s | %s |' % (m.group(1), m.group(2), iii, case.strip(), bnd, plus, o, sp, npr))
open('tbl-named.md', 'w').write('\n'.join(out) + '\n')
# (2) the tree runs
def cases(f, pat):
    r = {}
    for l in rd(f).split('\n'):
        g = re.match(pat, l)
        if g: r[g.group(1).strip()] = (int(g.group(2)), int(g.group(3)))
    return r
pt = r"  case (.{16,22}?)\s+largest III0 met\s+(\d+)\s+bound\s+(\d+)"
a, b = cases('t_iii-tree-21.out', pt), cases('t_iii-tree-22.out', pt)
out = ['| case (3-split of Y in (C2a), of X in (C2b)) | 6 × the number of Lemma A | largest III° met, run 21 | run 22 |', '|---|---|---|---|']
for k in sorted(set(a) | set(b)):
    out.append('| %s | %s | %s | %s |' % (k, (a.get(k) or b.get(k))[1], a[k][0] if k in a else '(case not met)', b[k][0] if k in b else '(case not met)'))
h = lambda f: (rd(f).split('\n') or [''])[0]
open('tbl-tree.md', 'w').write('\n'.join(out) + '\n\nRun 21: %s. Run 22: %s.\n' % (h('t_iii-tree-21.out'), h('t_iii-tree-22.out')))
# (3) the pair runs
pp = r"  case (.{1,26}?)\s+largest number of pairs met\s+(\d+)\s+\(its bound there\s+(\d+)\)"
runs = [('51', 't_pairs-51.out'), ('53 target', 't_pairs-53-target.out'), ('52', 't_pairs-52.out')]
R = [cases(f, pp) for _, f in runs]
keys = sorted(set().union(*[set(r) for r in R]))
out = ['| case | largest number of pairs met (its bound at that pair): run 51 | run 53 `target` | run 52 |', '|---|---|---|---|']
for k in keys:
    if k.endswith('P+'):
        base = k[:-2].strip()
        if all((k not in r) or (base in r and r[base] == r[k]) for r in R): continue
    out.append('| %s | %s |' % (k, ' | '.join('%d (%d)' % r[k] if k in r else '—' for r in R)))
open('tbl-pairs.md', 'w').write('\n'.join(out) + '\n\n' + ' '.join('Run %s: %s.' % (nm, h(f)) for nm, f in runs) + ' A line "P+" (the set of Lemma A⁺) is shown only where its numbers differ from the line of its case.\n')
# (4) the runs of t_s.py
runs = [('heavy-31', 't_s-heavy-31.out'), ('h4-33', 't_s-h4-33.out'), ('pal-32', 't_s-pal-32.out'), ('n7-34', 't_s-n7-34.out')]
pq = r"  largest (.{1,22}?)\s+met, (.{1,26}?)\s*:\s+(\d+)\s+on Z_(\d+)"
def tops(f):
    r = {}
    for l in rd(f).split('\n'):
        g = re.match(pq, l)
        if g:
            q, st, v, n = g.group(1).strip(), g.group(2).strip(), int(g.group(3)), g.group(4)
            r.setdefault(q, []).append((v, st, n))
    return r
T = [tops(f) for _, f in runs]
qs = ["S'", "S'+N'", "N'", "W(A)+|N'(A)|", "(b)", "(b2)", "(a) under 44444", "(b1) under 44444"]
assert all(max(v for v, _, _ in r["S'+N'"]) == max(v for v, _, _ in r["S' u N'"]) for r in T)
out = ['| quantity (largest met; with the structure of 5 and the modulus) | ' + ' | '.join('run %s' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]
def best(r, q, flt=None):
    c = [t for t in r.get(q, []) if flt is None or flt(t[1])]
    if not c: return '—'
    v, st, n = max(c)
    if flt is not None: return '%d' % v
    return '%d (%s, Z_%s)' % (v, st.replace(', ', ',').replace('not one full group of 5', 'not one full group'), n)
for q in qs: out.append('| %s | %s |' % (q.replace("W(A)+|N'(A)|", "W⁺(A)"), ' | '.join(best(r, q) for r in T)))
for q in ("S'", "N'", "S'+N'", "W(A)+|N'(A)|"):
    out.append('| %s, B (4,4,4,4,4) | %s |' % (q.replace("W(A)+|N'(A)|", "W⁺(A)"), ' | '.join(best(r, q, lambda s: s == '(4, 4, 4, 4, 4)') for r in T)))
    out.append('| %s, B not one full group of 5 | %s |' % (q.replace("W(A)+|N'(A)|", "W⁺(A)"), ' | '.join(best(r, q, lambda s: s.startswith('not one')) for r in T)))
open('tbl-ts.md', 'w').write('\n'.join(out) + '\n\n' + ' '.join('Run %s: %s.' % (nm, h(f)) for nm, f in runs) + ' (|S′ ∪ N′| had the same largest values as |S′| + |N′| in every run: asserted by `fmt.py`.)\n')
# (5) the row (12,4,4)
runs = [('named', 't_1244-named.out'), ('heavy-61', 't_1244-heavy-61.out'), ('tree-62', 't_1244-tree-62.out')]
T = [tops(f) for _, f in runs]
h0 = h
def h(f):
    l = h0(f)
    return l if l.startswith('multisets checked') else [x for x in rd(f).split('\n') if x.startswith('multisets checked')][0]
out = ['| quantity (largest met; where; modulus) | ' + ' | '.join('run %s' % nm for nm, _ in runs) + ' |', '|---|' + '---|' * len(runs)]
for q in ("III°", "O*(X)", "S'", "W(A)", "S'+N'", "outside F_0"): out.append('| %s | %s |' % (q.replace('*', '\\*'), ' | '.join(best(r, q) for r in T)))
open('tbl-1244.md', 'w').write('\n'.join(out) + '\n\n' + ' '.join('Run %s: %s.' % (nm, h(f)) for nm, f in runs) + '\n')
print('tables written:', sorted(glob.glob('tbl-*.md')))
