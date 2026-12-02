"""combine-class-2e.py SEALED-KEY E-KEY EXTRA-REPORT OUT SEALED-REPORT... -- the classers' lines for the sheets of the variant (M1 at the ends only),
in that variant's sheet numbers: for a copy whose six pages are the same on both sheets, the line a classer gave for the sealed sheet; for the
others, the line of the fresh instance that classed the extra sheets."""
import csv, re, sys
skey, ekey, extra, out = sys.argv[1:5]; reports = sys.argv[5:]
S = {r['identifier']: r for r in csv.DictReader(open(skey))}; E = {r['identifier']: r for r in csv.DictReader(open(ekey))}
PAT = r'^sheet (\d\d): (a=. b=. c=. d=. e=. f=. \|.*)$'
sl = {}
for f in reports:
    for m in re.finditer(PAT, open(f, encoding='utf-8').read(), re.M): sl[int(m.group(1))] = m.group(2)
xl = {int(m.group(1)): m.group(2) for m in re.finditer(PAT, open(extra, encoding='utf-8').read(), re.M)}
same = other = 0
with open(out, 'w', encoding='utf-8') as f:
    for it, e in sorted(E.items(), key=lambda kv: int(kv[1]['sheet'])):
        n = int(e['sheet'])
        if it in S and all(S[it][k] == e[k] for k in 'abcdef'): f.write('sheet %02d: %s\n' % (n, sl[int(S[it]['sheet'])])); same += 1
        else: f.write('sheet %02d: %s\n' % (n, xl[n])); other += 1
print('%d lines from the sealed sheets, %d from the extra sheets' % (same, other))
