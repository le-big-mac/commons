"""The Old/New pairs of the reader's report on section 40, in its order: for each the number of the finding it stands
under, whether that finding is REQUIRED or OFFERED, and the source file named on the line before the pair.
usage: parse_findings40.py   (writes findings-reader.json)"""
import io, json, re
t = io.open('report-reader.md', encoding='utf-8').read()
i = t.index('## Findings, gravest first'); j = t.index('## What held')
L = t[i:j].split('\n'); out = []; cur = kind = src = None
for k, l in enumerate(L):
    m = re.match(r'\*\*(\d+)\. (REQUIRED|OFFERED)\.', l)
    if m: cur, kind, src = int(m.group(1)), m.group(2), None
    m = re.fullmatch(r'`([^`]+)`', l.strip())
    if m and not l.startswith('    '): src = m.group(1)
    if l.startswith('    Old: '):
        assert L[k + 1].startswith('    New: ') and src, (cur, l[:60])
        out.append({'finding': cur, 'kind': kind, 'file': src, 'old': l[len('    Old: '):], 'new': L[k + 1][len('    New: '):]})
json.dump(out, open('findings-reader.json', 'w'), indent=1, ensure_ascii=False)
for k, p in enumerate(out): print(k, p['finding'], p['kind'], p['file'].split('/')[-1], '|', p['old'][:50])
print(len(out), 'pairs;', sum(p['kind'] == 'REQUIRED' for p in out), 'under required findings;', len(set(p['finding'] for p in out if p['kind'] == 'REQUIRED')), 'required findings with pairs')
