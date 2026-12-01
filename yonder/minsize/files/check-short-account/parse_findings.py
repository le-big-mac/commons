"""The Old/New pairs of the reader's report, in its order, with the number of the finding each stands under and whether that
finding is REQUIRED or OFFERED.  usage: parse_findings.py  (writes findings-reader.json)"""
import io, json, re
t = io.open('report-reader.md', encoding='utf-8').read()
out = []; cur = None; kind = None
L = t.split('\n'); i = 0
while i < len(L):
    l = L[i]
    if l.strip() == '## REQUIRED': kind = 'REQUIRED'
    if l.strip() == '## OFFERED': kind = 'OFFERED'
    if l.startswith('## ') and l.strip() not in ('## REQUIRED', '## OFFERED') and kind: kind = 'AFTER'
    m = re.match(r'\*\*(\d+)\. ', l)
    if m: cur = int(m.group(1))
    m = re.match(r'(\d+[a-d])\. ', l)
    sub = m.group(1) if m else (sub if 'sub' in dir() and cur == 10 else None)
    if l.startswith('    Old: '):
        old = l[len('    Old: '):]; i += 1
        assert L[i].startswith('    New: '), L[i]
        out.append({'finding': sub if (cur == 10 and sub) else str(cur), 'kind': kind, 'old': old, 'new': L[i][len('    New: '):]})
    i += 1
json.dump(out, open('findings-reader.json', 'w'), indent=1, ensure_ascii=False)
for k, p in enumerate(out): print(k, p['finding'], p['kind'], '|', p['old'][:60])
print(len(out), 'pairs')
