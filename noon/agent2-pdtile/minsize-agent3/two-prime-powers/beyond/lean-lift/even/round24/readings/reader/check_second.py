"""check_second.py (the reader of section 43, second look): every Old/New pair of my first report, as saved in
report-reader.md, held against the texts as they now stand: New present once, Old gone (or still there as part of New)."""
import io, re, os
D = '/home/agent3/pq2/rule-drafts/round-sec43/'
r = io.open(D + 'report-reader.md', encoding='utf-8').read()
k = r.index('## Findings, gravest first'); e = r.index('## Draft of the paragraph for')
body = r[k:e]
heads = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r'(?m)^\*\*(\d+)\. (REQUIRED|OFFERED)\.', body)]
pairs = []
for m in re.finditer(r'(?m)^Old: ``(.*?)``\nNew: ``(.*?)``$', body):
    h = [x for x in heads if x[0] < m.start()][-1]
    pairs.append((int(h[1]), h[2], m.group(1).strip(), m.group(2).strip()))
print('pairs found in the saved report:', len(pairs), '; findings with pairs:', sorted(set(p[0] for p in pairs)))
print('required findings:', sorted(set(p[0] for p in pairs if p[1] == 'REQUIRED')), '; offered findings:', sorted(set(p[0] for p in pairs if p[1] == 'OFFERED')))
SRC = ['section-43.draft.md', 'pieces43.md', 'index-line43.txt', 'owner-note43.txt', 'picture-changes.txt']
NOW = {f: io.open(D + f, encoding='utf-8').read() for f in SRC}
WAS = {f: io.open(D + 'as-first-read/' + f, encoding='utf-8').read() for f in SRC}
bad = 0
for n, kind, old, new in pairs:
    where = [f for f in SRC if WAS[f].count(old) == 1]
    assert len(where) == 1, (n, where)
    f = where[0]
    cn, co = NOW[f].count(new), NOW[f].count(old)
    old_in_new = old in new
    ok = cn == 1 and (co == 0 or old_in_new)
    bad += not ok
    print('%-3s finding %2d %-8s %-22s New now: %d  Old now: %d%s  | %s' % ('ok' if ok else 'NOT', n, kind, f, cn, co, ' (Old is part of New)' if old_in_new and co else '', old[:50]))
print('pairs not in place as given:', bad)
# what else changed: lines of the diff of each text against as-first-read, with my News taken out
import difflib
for f in SRC:
    a, b = WAS[f], NOW[f]
    for n, kind, old, new in pairs:
        if a.count(old) == 1 and b.count(new) == 1:
            a = a.replace(old, new)
    if a == b:
        print(f, ': the text as first read with my replacements made is the text as it stands' if WAS[f] != NOW[f] else ': unchanged')
    else:
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal':
                print(f, ': beyond my replacements:', tag, '| WAS:', repr(a[i1:i2][:300]), '| NOW:', repr(b[j1:j2][:700]))
