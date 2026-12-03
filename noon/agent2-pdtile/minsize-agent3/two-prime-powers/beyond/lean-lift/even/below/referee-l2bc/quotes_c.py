# Second look, point 4: the quotations of the revised text, counted my own way: every stretch between two
# straight double quotes (up to four inner quote marks allowed, the longest first) is looked up, line breaks
# taken out, in the final texts R, T200, N, L1, T24, the two other referees' reports, the plan and the text as returned.
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
flat = lambda p: re.sub(r'\s+', ' ', open(p).read())
SRC = {'R': flat(B + 'r/result.final.md'), 'T200': flat(B + 't200/result.final.md'), 'N': flat(B + 'n1/result.final.md'), 'L1': flat(B + 'l1/result.final.md'),
       'T24': flat(B + '../round24e/t24/result.final.md'), 'l2ba': flat(B + 'report-referee-l2ba.md'), 'l2bb': flat(B + 'report-referee-l2bb.md'),
       'plan': flat(B + 'plan-tail/plan-tail.md'), 'as returned': flat(B + 'l2b/result.as-returned.md')}
FINAL = ('R', 'T200', 'N', 'L1', 'T24')
lines = open(B + 'l2b/result.as-at-second-look.md').read().split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('## ')]
def part(n):
    s = [i for i in idx if lines[i].startswith('## %d.' % n)][0]
    e = [i for i in idx if i > s]
    return re.sub(r'\s+', ' ', ' '.join(lines[s:(e[0] if e else len(lines))]))
def scan(txt, minlen=12):
    qs = [m.start() for m in re.finditer('"', txt)]
    found = []; missed = []
    i = 0
    while i < len(qs) - 1:
        hit = None
        for j in range(min(i + 5, len(qs) - 1), i, -1):
            c = txt[qs[i] + 1:qs[j]].strip()
            if len(c) < minlen: continue
            where = [k for k, s in SRC.items() if c in s]
            if where:
                hit = (j, c, where); break
        if hit:
            found.append((hit[1], hit[2])); i = hit[0] + 1
        else:
            c = txt[qs[i] + 1:qs[i + 1]].strip()
            if len(c) >= minlen: missed.append(c)
            i += 1
    return found, missed
which = [int(a) for a in sys.argv[1:]] or [9]
for n in which:
    txt = part(n)
    found, missed = scan(txt)
    fin = [f for f in found if any(k in FINAL for k in f[1])]
    by = {}
    for c, w in found:
        k = [x for x in w if x in FINAL]
        key = k[0] if k else w[0]
        by[key] = by.get(key, 0) + 1
    print('part %d: stretches between quote marks of twelve or more signs found word for word in a source: %d (in a final text: %d); by first source: %s; not found: %d'
          % (n, len(found), len(fin), by, len(missed)))
    for c in missed:
        print('    NOT FOUND: %s' % c[:200])
    if '-v' in sys.argv or n == 9:
        for c, w in found:
            print('    found in %s: %s' % ('/'.join(w), c[:110]))
print('RESULT quotes_c done')
