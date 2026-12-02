"""inplace.py [WIDTH]: each piece of pieces47.md at its places in the four candidate pages, with the text before it."""
import sys
D = '/home/agent3/pq2/rule-drafts/round-sec47/'
w = int(sys.argv[1]) if len(sys.argv) > 1 else 520
L = open(D + 'pieces47.md', encoding='utf-8').read().split('\n')
P = {}
for n, l in enumerate(L):
    if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
print(len(P), 'pieces')
C = {f: open(D + f + '.candidate.md', encoding='utf-8').read() for f in ('note', 'front', 'clock', 'signs')}
only = sys.argv[2:] 
for k, v in P.items():
    if only and k not in only: continue
    key = v.strip()
    found = False
    for f, t in C.items():
        i = 0
        while True:
            i = t.find(key, i)
            if i < 0: break
            found = True
            ln = t.count('\n', 0, i) + 1
            head = ''
            # the last heading before the place
            j = t.rfind('\n## ', 0, i)
            if j >= 0: head = t[j + 1:t.find('\n', j + 1)][:90]
            print('=== %s in %s, line %d (under: %s)' % (k, f, ln, head))
            print('   BEFORE: …' + t[max(0, i - w):i].replace('\n', ' ⏎ '))
            print('   PIECE : ' + key[:160] + ('…' if len(key) > 160 else ''))
            i += len(key)
    if not found: print('=== %s: NOT FOUND in any candidate' % k)
