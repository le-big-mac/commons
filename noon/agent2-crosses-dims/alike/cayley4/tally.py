"""tally.py : every graph of the census that passes the plain test of the eigenvalues (passed-final.tsv), with what each exhaustive method
said of it, read from the methods' own print-outs:
   S  the CP-SAT solver (cpsat-list.py: cpsat-*.tsv; cpsat.py on single graphs: cpsat-660-*.out, cpsat-single-*.out): NONE when infeasible;
   V  every 0/1 vector of the space of the constant and the needed eigenvectors (subspace2.py: subspace-final.tsv): NONE, or TOO LARGE;
   A  the alphabet search in one eigenspace (alphabet.py: alphabet-*.out): NONE when no vector has letters only;
   F  the alphabet search finished by the exact cover search on each vector (finish.py, finish2.py: finish*.out): NONE when no vector
      leads to a packing.
   X  the plain exact cover search (cover-census.py: cover-*.out; no solver, no eigenvectors): NONE when it ends without a packing.
A graph is DECIDED when at least one method says NONE (each is exhaustive) and none says PACKING; the tally also counts the graphs
that two methods of different kinds decide (S on one side; V, A or F on the other).  It stops if any print-out reports a packing."""
import glob, os, re, sys
H = '/home/agent2/cayley-census/'; rows = [tuple(l.rstrip('\n').split('\t')[:3]) for l in open(H + 'passed-final.tsv', encoding='utf-8') if l.strip()]; keys = {(f, int(l), int(h)) for f, l, h in rows}; assert len(keys) == len(rows)
verdict = {k: {} for k in keys}; packing = []
def put(k, m, v):
    if k not in verdict: return
    old = verdict[k].get(m)
    if old == 'NONE' and v != 'NONE': return          # (a later run that did not decide does not undo one that did)
    verdict[k][m] = v
for f in sorted(glob.glob(H + 'cpsat-second-look.*.tsv') + glob.glob(H + 'cpsat-new.*.tsv') + glob.glob(H + 'cpsat-more.*.tsv')):
    for l in open(f, encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if len(p) < 4: continue
        k = (p[0], int(p[1]), int(p[2]))
        if p[3] == 'A PERFECT PACKING': packing.append((k, 'S'))
        put(k, 'S', 'NONE' if p[3] == 'NONE' else 'not decided')
for f in sorted(glob.glob(H + 'cpsat-660-*.out') + glob.glob(H + 'cpsat-single-*.out')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(quarticcay_\d+\.s6) line (\d+), \d+ points, (\d) layers: (NONE by the CP-SAT solver|A PERFECT PACKING|NOT DECIDED)', l)
        if m:
            k = (m.group(1), int(m.group(2)), int(m.group(3)))
            if m.group(4).startswith('A PERFECT'): packing.append((k, 'S'))
            put(k, 'S', 'NONE' if m.group(4).startswith('NONE') else 'not decided')
if os.path.exists(H + 'subspace-final.tsv'):
    for l in open(H + 'subspace-final.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t'); k = (p[0], int(p[1]), int(p[2]))
        if p[4] == 'PACKING': packing.append((k, 'V'))
        put(k, 'V', 'NONE' if p[4] == 'NONE' else 'too large (%s)' % p[3])
for f in sorted(glob.glob(H + 'alphabet-*.out')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(quarticcay_\d+\.s6) line (\d+), \d+ points, (\d) layers: (.*)', l)
        if not m: continue
        k = (m.group(1), int(m.group(2)), int(m.group(3))); t = m.group(4)
        if 'NO PACKING' in t: put(k, 'A', 'NONE')
        elif 'VECTORS WITH LETTERS ONLY' in t: put(k, 'A', 'vectors')
        elif 'TOO MANY TRIES' in t: put(k, 'A', 'too many')
for f in sorted(glob.glob(H + 'finish*.out')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(quarticcay_\d+\.s6) line (\d+): of (\d+) vectors, (\d+) lead to A PERFECT PACKING', l)
        if not m: continue
        for h in (3, 4, 5):
            k = (m.group(1), int(m.group(2)), h)
            if k in verdict:
                if m.group(4) != '0': packing.append((k, 'F'))
                put(k, 'F', 'NONE' if m.group(4) == '0' else 'PACKING')
for f in sorted(glob.glob(H + 'cover-*.out')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(quarticcay_\d+\.s6) line (\d+), \d+ points, (\d) layers: (NONE by the exact cover search|A PERFECT PACKING)', l)
        if m:
            k = (m.group(1), int(m.group(2)), int(m.group(3)))
            if m.group(4).startswith('A PERFECT'): packing.append((k, 'X'))
            put(k, 'X', 'NONE')
assert not packing, ('A PRINT-OUT REPORTS A PACKING', packing[:5])
out = open(H + 'tally.tsv', 'w', encoding='utf-8'); out.write('file\tline\tlayers\tsolver\tvectors\talphabet\tfinished\tplain exact cover\n'); und = []; summary = {}
for k in sorted(verdict, key=lambda k: (k[2], int(k[0][len('quarticcay_'):-3]), k[1])):
    v = verdict[k]; out.write('%s\t%d\t%d\t%s\t%s\t%s\t%s\t%s\n' % (k[0], k[1], k[2], v.get('S', '-'), v.get('V', '-'), v.get('A', '-'), v.get('F', '-'), v.get('X', '-')))
    s = v.get('S') == 'NONE'; o = any(v.get(m) == 'NONE' for m in 'VAFX'); n = int(k[0][len('quarticcay_'):-3]); a = summary.setdefault((k[2], n), [0, 0, 0, 0, 0]); a[0] += 1; a[1] += s; a[2] += o; a[3] += (s and o); a[4] += (s or o)
    if not (s or o): und.append(k)
out.close()
print('layers  points  pass the plain test  NONE by the solver  NONE by a search of my own  by both  decided')
for (h, n), a in sorted(summary.items()): print('%6d  %6d  %19d  %18d  %32d  %7d  %7d' % (h, n, a[0], a[1], a[2], a[3], a[4]))
for h in (3, 4, 5):
    t = [sum(a[i] for (hh, n), a in summary.items() if hh == h) for i in range(5)]; print('%d layers in all: %d pass the plain test; NONE by the solver %d; NONE by a search of my own %d; by both %d; decided %d' % (h, t[0], t[1], t[2], t[3], t[4]))
print('graphs in the list: %d; decided (no packing): %d; NOT DECIDED: %d %s' % (len(verdict), len(verdict) - len(und), len(und), und[:20]))
