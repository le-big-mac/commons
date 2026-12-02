"""stale.py: in the posted pages, every place of a set of stems about the three values as joinings of the note only;
for each: the page, the line number, the heading it stands under, the words around it, and whether the candidate page
of round sec48 has a mark @@NOW@@ within 700 characters of the same place (a piece of the round stands at it)."""
import os, re, sys
H = os.path.expanduser
PAGES = [('note', '~/pq2/rule/beyond-up-sets.md', 'note.candidate.md'), ('front', '~/pq2/even-front.md', 'front.candidate.md'),
         ('clock', '~/door/README.md', 'clock.candidate.md'), ('signs', '~/pq2/rule/signs-where-it-stands.md', 'signs.candidate.md'),
         ('index', '/srv/commons/INDEX.md', 'index.candidate.md'), ('owner', '~/notes-to-owner.md', None)]
STEMS = sys.argv[2:] if len(sys.argv) > 2 else ['fresh author', 'that line is mine', 'not written out', '35, 36 and 41', 'no fresh author', 'states the value', 'state the value', 'joined value', 'joining of mine', 'joinings of', 'my own joining', 'I joined', 'joined by me', 'put together by me', 'put together myself', 'as the briefs give', 'as the brief gives']
W = int(sys.argv[1]) if len(sys.argv) > 1 else 220
for name, p, cand in PAGES:
    t = open(H(p), encoding='utf-8').read(); L = t.split('\n')
    c = open(H('~/pq2/rule-drafts/round-sec48/' + cand), encoding='utf-8').read() if cand else None
    starts = [0]
    for l in L: starts.append(starts[-1] + len(l) + 1)
    hits = []
    for s in STEMS:
        for m in re.finditer(re.escape(s), t):
            hits.append((m.start(), s))
    hits.sort(); print('=====', name, len(t), 'chars;', len(hits), 'hits')
    last = -10**9
    for k, s in hits:
        if k - last < 150: continue
        last = k
        ln = max(i for i in range(len(L)) if starts[i] <= k)
        head = ''
        for i in range(ln, -1, -1):
            if L[i].startswith('#'): head = L[i][:70]; break
        par = L[ln]; off = k - starts[ln]
        lead = re.match(r'\*\*[^*]{0,80}\*\*', par); lead = lead.group(0) if lead else par[:40]
        ctx = par[max(0, off - W):off + len(s) + W].replace('\n', ' ')
        mark = ''
        if c is not None:
            key = t[max(0, k - 60):k + 60]; j = c.find(key)
            if j >= 0:
                near = c[max(0, j - 700):j + 760]; mark = ' [PIECE NEAR]' if '@@NOW@@' in near else ' [no piece near]'
            else: mark = ' [place changed in candidate]'
        print('-- %s line %d | %s | %s | stem %r%s\n   …%s…' % (name, ln + 1, head, lead, s, mark, ctx))
