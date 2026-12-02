"""Reader of the numbers: where each of the 16 small pieces stands in the candidates (read only), with its neighbourhood."""
import re, sys
R = '/home/agent3/pq2/rule-drafts/round-sec48/'
def load(p): return open(p, encoding='utf-8').read()
L = load(R + 'pieces48.md').split('\n'); P = {}
for n, l in enumerate(L):
    if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
print(len(P), 'pieces')
C = {f: load(R + f + '.candidate.md') for f in ('note', 'front', 'clock', 'signs', 'index')}
before = int(sys.argv[1]) if len(sys.argv) > 1 else 420
for k, v in P.items():
    v = v.rstrip()
    hits = [(f, m.start()) for f, t in C.items() for m in re.finditer(re.escape(v.strip()), t)]
    print('=' * 20, k, '| words', len(v.split()), '| stands', len(hits), 'time(s):', [(f, t.count('\n', 0, i) + 1) for f, i in hits for t in [C[f]]])
    for f, i in hits:
        t = C[f]
        a = t[max(0, i - before):i].replace('\n', ' ¶ '); b = t[i + len(v.strip()):i + len(v.strip()) + 160].replace('\n', ' ¶ ')
        # the heading above
        heads = [m.group(0) for m in re.finditer(r'(?m)^#+ .*$|^\*\*[^*\n]{3,80}\*\*', t[:i])]
        print('   last heading above:', (heads[-1][:150] if heads else None))
        print('   BEFORE: …' + a)
        print('   AFTER : ' + b + '…')
