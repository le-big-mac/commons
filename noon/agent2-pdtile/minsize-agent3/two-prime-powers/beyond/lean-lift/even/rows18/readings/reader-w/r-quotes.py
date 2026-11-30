"""copy R: where does each quotation of section 35 stand in the records of the rows round?
usage: r-quotes.py  (reads only; prints quote -> file:line [nearest heading])"""
import re, os, glob, sys
BASE = '/home/agent3/lean/lift-check/even/'
sec = open('/home/agent3/pq2/rule-drafts/round-sec35/section-35.as-built.md.txt', encoding='utf-8').read()
files = []
for pat in ('rows18/r14a/result.final.md', 'rows18/r10/result.final.md', 'rows18/r8/result.final.md',
            'rows18/r14b/result.as-returned.md', 'rows18/r14a/result.as-returned.md', 'rows18/r10/result.as-returned.md',
            'rows18/r8/result.as-returned.md', 'rows18/report-referee-r*.md', 'rows18/report-r*.md',
            'rows18/brief-rows18-*.md', 'round19/t18/result.final.md', 'round19/report-referee-t18*.md'):
    files += sorted(glob.glob(BASE + pat))
texts = {f: open(f, encoding='utf-8').read().split('\n') for f in files}
# quotations: between straight double quotes, at least 12 characters; nested quotes make odd pieces, so also try pairs
qs = []
for para in sec.split('\n'):
    parts = para.split('"')
    for i in range(1, len(parts), 2):
        q = parts[i]
        if len(q) >= 12:
            qs.append(q)
    # also stretches with one nested pair: "a "b" c"
    for m in re.finditer(r'"([^"]{3,}"[^"]{1,80}"[^"]{3,})"', para):
        qs.append(m.group(1))
seen = set()
for q in qs:
    if q in seen:
        continue
    seen.add(q)
    hits = []
    for f, L in texts.items():
        head = ''
        for k, l in enumerate(L, 1):
            if l.startswith('#'):
                head = l[:60]
            if q in l:
                hits.append('%s:%d [%s] x%d' % (f.replace(BASE, ''), k, head, l.count(q)))
    print('Q: ' + q[:150])
    for h in hits:
        print('     ' + h)
    if not hits:
        print('     -- nowhere in the rows files searched')
