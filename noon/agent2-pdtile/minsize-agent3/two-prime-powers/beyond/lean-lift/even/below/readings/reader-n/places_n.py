"""Reader of numbers: where each piece of pieces50.md stands in the four candidate pages; for the note: in which section."""
import io, re
R = '/home/agent3/pq2/rule-drafts/round-sec50/'
L = io.open(R + 'pieces50.md', encoding='utf-8').read().split('\n')
P = {}
for n, l in enumerate(L):
    if l.startswith('=== '): P[l[4:].strip()] = L[n + 1]
print('pieces:', len(P))
pages = {k: io.open(R + k + '.candidate.md', encoding='utf-8').read() for k in ('note', 'front', 'clock', 'signs')}
def secs(text, pos):
    f = re.findall(r'\n## (\d+)\. ', text[:pos]); return int(f[-1]) if f else 0
tot = {}
for k, v in P.items():
    out = []
    for pg, t in pages.items():
        key = v.strip()
        key2 = key.replace('@@READCLOCK@@', '')
        c = t.count(key)
        if c == 0 and '@@READCLOCK@@' in key:
            a, b = key.split('@@READCLOCK@@'); c = t.count(a.strip())
            key = a.strip()
        if c:
            ps = [m.start() for m in re.finditer(re.escape(key), t)]
            if pg == 'note': out.append('%s x%d in sections %s' % (pg, c, [secs(t, p) for p in ps]))
            else: out.append('%s x%d' % (pg, c))
            tot[pg] = tot.get(pg, 0) + c
    print('  %-14s words %3d : %s' % (k, len(v.split()), '; '.join(out) if out else 'NOWHERE'))
print('places by page:', tot)
t = pages['note']
i = t.find('\n## 50. '); j = t.find('\n## Files'); sec = t[i:j]
print('section 50 in candidate: words', len(sec.split()), ' equal to the draft:', sec.strip() == io.open(R + 'section-50.draft.md', encoding='utf-8').read().strip())
# brackets dated @@NOW@@ of 3 December in the note outside section 50, by section
rest = t[:i] + t[j:]
by = {}
for m in re.finditer(r'\[[Aa]dded @@NOW@@ UTC, 3 December', rest): by[secs(rest, m.start())] = by.get(secs(rest, m.start()), 0) + 1
print('brackets "[Added @@NOW@@ UTC, 3 December" outside section 50, by section:', sorted(by.items()), 'total', sum(by.values()))
for pg in ('front', 'clock', 'signs'):
    print(pg, ': places of @@NOW@@:', pages[pg].count('@@NOW@@'), '; of "3 December":', pages[pg].count('3 December'))
# contexts
def ctx(t, key, a=420, b=60):
    p = t.find(key); return re.sub(r'\s+', ' ', t[max(0, p - a):p + len(key) + b])
print('--- sec18-open context:\n', ctx(t, P['sec18-open'].strip()[:60], 900, 0))
print('--- sec30-records context:\n', ctx(t, P['sec30-records'].strip(), 520, 0))
print('--- sec31-records context:\n', ctx(t, P['sec31-records'].strip(), 520, 0))
print('--- sec18-tables context:\n', ctx(t, P['sec18-tables'].strip()[:50], 900, 0))
print('--- sec21-proved context:\n', ctx(t, P['sec21-proved'].strip()[:50], 500, 0))
