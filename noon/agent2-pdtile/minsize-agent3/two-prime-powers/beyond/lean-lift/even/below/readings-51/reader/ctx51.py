"""Show each small piece of round sec51 at its place in the candidate pages: the 700 characters before it and the piece."""
import io, sys
R = '/home/agent3/pq2/rule-drafts/round-sec51/'
def load(p): return io.open(p, encoding='utf-8').read()
L = load(R + 'pieces51.md').split('\n')
P = {l[4:].strip(): L[n + 1] for n, l in enumerate(L) if l.startswith('=== ')}
where = {'sec18-a': 'note', 'sec18-b': 'note', 'sec50-nobody': 'note', 'files': 'note', 'front-row': 'front', 'signs-changed': 'signs',
         'signs-short': 'signs', 'signs-2': 'signs', 'signs-4every': 'signs', 'signs-4below': 'signs', 'clock-last': 'clock'}
before = int(sys.argv[1]) if len(sys.argv) > 1 else 700
aft = int(sys.argv[2]) if len(sys.argv) > 2 else 300
for k, page in where.items():
    s = load(R + page + '.candidate.md'); p = P[k].rstrip()
    n = s.count(p); i = s.find(p)
    print('=====', k, 'in', page, '| places:', n)
    if i < 0: print('NOT FOUND'); continue
    print('...' + s[max(0, i - before):i] + '<<<' + p + '>>>' + s[i + len(p):i + len(p) + aft] + '...')
    print()
