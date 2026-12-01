"""The Old/New pairs of the reader's report on round lib5, in its order, with the finding's number and kind.
usage: parse_findings.py   (writes findings-reader.json)"""
import io, json, re
t = io.open('report-reader.md', encoding='utf-8').read()
i = t.index('## Findings, gravest first'); j = t.index('## Sentence by sentence, where no finding stands')
L = t[i:j].split('\n'); out = []; cur = kind = None
for k, l in enumerate(L):
    m = re.match(r'\*\*(\d+)\. (REQUIRED|OFFERED)', l)
    if m: cur, kind = int(m.group(1)), m.group(2)
    if l.startswith('    Old: '):
        n = k + 1
        while not L[n].startswith('    New: '): n += 1
        assert n <= k + 2, (cur, n - k)
        out.append({'finding': cur, 'kind': kind, 'file': 'make_lib5.py', 'old': l[len('    Old: '):], 'new': L[n][len('    New: '):]})
json.dump(out, open('findings-reader.json', 'w'), indent=1, ensure_ascii=False)
for k, p in enumerate(out): print(k, p['finding'], p['kind'], '|', p['old'][:70])
print(len(out), 'pairs;', len(set(p['finding'] for p in out if p['kind'] == 'REQUIRED')), 'required findings with pairs;', len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', t[i:j])), 'required findings')
