# Look-ups in the final texts of L1, T200, N: the "Given" lines taken in (G4), the seventeen numbers in T200, N's heads.
import re
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
L1 = open(B + 'l1/result.final.md', encoding='utf-8').read()
T200 = open(B + 't200/result.final.md', encoding='utf-8').read()
N = open(B + 'n1/result.final.md', encoding='utf-8').read()
l1, t200, n1 = norm(L1), norm(T200), norm(N)

def show(name, t, q, w=260, mx=6):
    k = 0
    for m in re.finditer(re.escape(q), t):
        k += 1
        if k <= mx:
            a, b = max(0, m.start() - w), min(len(t), m.end() + w)
            print('   [%s #%d at %d] …%s…' % (name, k, m.start(), t[a:b]))
    print('   -> "%s" in %s: %d times' % (q, name, k))

print('== L1: quotations of (G4)')
for q in ['the definition of U(r) in R\'s Statement 3 (nothing of its proof); Statements 1, 2, 5',
          'one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence',
          'that the sums are |E| and the sum of (O6) is R\'s (O3), (O6), (R4)',
          'Statement 2 (b)']:
    print(' count of "%s": %d' % (q[:70], l1.count(q)))
print('== L1: every "Given" place')
for m in re.finditer(r'Given', l1):
    a, b = max(0, m.start() - 90), min(len(l1), m.end() + 330)
    print('   [at %d] …%s…' % (m.start(), l1[a:b]))
print('== L1: (ii′) words of part 7')
show('L1', l1, '0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201', 200)
print('== L1: where do "## " heads stand (positions)')
for m in re.finditer(r'(^|\n)(#{1,3} [^\n]*)', L1):
    print('   ', len(norm(L1[:m.start()])), m.group(2)[:90])

print('== T200: the seventeen numbers as separate numbers')
vals = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]
for i, v in enumerate(vals, 1):
    ms = [m for m in re.finditer(r'(?<![\d.,])' + str(v) + r'(?![\d])', t200)]
    if v >= 100:
        print('  b(%d) = %d: %d times as a separate number' % (i, v, len(ms)))
        for m in ms:
            print('      …%s…' % t200[max(0, m.start() - 70):m.end() + 50])
        ms2 = [m for m in re.finditer(str(v), t200)]
        print('      (as a substring of anything: %d times)' % len(ms2))
print('  "0, 2, 2, 6, 8, 22" in T200:', t200.count('0, 2, 2, 6, 8, 22'), '; "b(5)" in T200:', t200.count('b(5)'))
show('T200', t200, 'b(5)', 110)
show('T200', t200, 'inputs200', 110)
print('== T200: quotations of part 1 / (G2) that the changes add')
for q in ['os(19) = 49036 = 16668 + 8·4046, os(21) = 184582 = 62838 + 8·15218', '3538 ≤ 4654 and 13072 ≤ 17394',
          'os(r) = NU(r) + b(5)·b(r − 5) = NU(r) + 8·b(r − 5)', 'word for word', 'below 18']:
    print('  count of "%s": %d' % (q, t200.count(q)))
print('== T200: (I°) (c)')
show('T200', t200, 'word for word', 300)
print('== N: the "Given" for (a)')
for m in re.finditer(r'Given', n1):
    a, b = max(0, m.start() - 60), min(len(n1), m.end() + 900)
    seg = n1[a:b]
    if '(a)' in seg[:400] or 'A1' in seg:
        print('   [at %d] …%s…' % (m.start(), seg))
