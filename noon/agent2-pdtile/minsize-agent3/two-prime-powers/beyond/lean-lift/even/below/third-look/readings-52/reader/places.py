"""Reader of section 52: each of the ten small pieces at its place in the candidate pages: how often it stands, in
which page, and the 700 characters before it and 200 after it."""
import io, re
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
def rd(p): return io.open(p, encoding='utf-8').read()
L = rd(S + 'pieces52.md').split('\n')
P = {l[4:].strip(): L[n + 1] for n, l in enumerate(L) if l.startswith('=== ')}
print(len(P), 'pieces')
pages = {f: rd(S + f + '.candidate.md') for f in ('note', 'front', 'clock', 'signs')}
for k, v in P.items():
    key = v.strip()
    key = key.replace('@@READCLOCK@@', '@@READCLOCK@@')
    for f, t in pages.items():
        c = t.count(key)
        if c:
            i = t.find(key)
            print('=== %s: in %s, %d place(s), at character %d of %d' % (k, f, c, i, len(t)))
            print('   BEFORE: …' + t[max(0, i - 700):i].replace('\n', ' ⏎ '))
            print('   PIECE : ' + key[:160] + ' …')
            print('   AFTER : ' + t[i + len(key):i + len(key) + 200].replace('\n', ' ⏎ '))
    if not any(key in t for t in pages.values()): print('=== %s: NOT FOUND in any candidate page' % k)
