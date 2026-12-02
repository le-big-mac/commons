"""Round sec48: the Old -> New pairs of a reader's report, each with the source files in which its Old stands and how
often (white space apart).  The forms are those of round 22's parser.  Writes findings-NAME.json and prints a list.
usage: parse_findings48.py REPORT NAME      e.g.  parse_findings48.py report-reader-words.md words"""
import json, os, re, sys
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round22/mine')); sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs, flat
from pairs22 import P5, P6, P8, P9
SOURCES = [f for f in ["section-48.draft.md", "pieces48.md", "index-line48.txt", "owner-note48.txt", "readindex48.txt", "readowner48.txt", "readclock48.txt", "read48.txt", "read48-candidate.txt", "readclock48-candidate.txt", "readindex48-candidate.txt", "readowner48-candidate.txt", "build_sec48.py"] if os.path.exists(f)]
path, name = sys.argv[1], sys.argv[2]
t = open(path, encoding='utf-8').read(); k = t.find('## Report (the reader)'); body = t[k:] if k >= 0 else t
pp = [(n, kd, o, w, None) for n, kd, o, w in read_pairs(path)]; have = {o for n, kd, o, w, _ in pp}
for pat, go, gn in ((P5, 2, 4), (P6, 1, 2), (P9, 2, 4)):
    for m in pat.finditer(body):
        o, w = flat(m.group(go)), flat(m.group(gn))
        if o in have: continue
        before = body[:m.start()]; near = before[-900:]
        ks = [x.group(0) for x in re.finditer(r'REQUIRED|OFFERED', near)] or ['?']
        ns = re.findall(r'(?:^|\n)[#\s]*\**\s*([A-Z]{1,2}\d{0,2}|\d+)[.,: )(]', near)
        pp.append((ns[-1] if ns else '?', ks[-1], o, w, m.start())); have.add(o)
for m in P8.finditer(body):
    o, w = flat(m.group(3)), flat(m.group(5))
    if o in have: continue
    ns = re.findall(r'\*\*([A-Z]{1,2}\d{0,2}|\d+)[,.]', m.group(0)[:30]); pp.append((ns[0] if ns else '?', m.group(1), o, w, m.start())); have.add(o)
SRC = {f: flat(open(f, encoding='utf-8').read()) for f in SOURCES}
out = []
for n, kd, o, w, _ in pp:
    where = [(f, SRC[f].count(o)) for f in SOURCES if SRC[f].count(o)]
    if not where and any(SRC[f].count(o.replace('\\*', '*')) for f in SOURCES):
        o, w = o.replace('\\*', '*'), w.replace('\\*', '*'); where = [(f, SRC[f].count(o)) for f in SOURCES if SRC[f].count(o)]
    out.append(dict(name=n, kind=kd, old=o, new=w, where=where))
json.dump(out, open('findings-%s.json' % name, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('%d pairs: %d REQUIRED, %d OFFERED, %d ?; found once in one source: %d' % (len(out), sum(p['kind'] == 'REQUIRED' for p in out), sum(p['kind'] == 'OFFERED' for p in out), sum(p['kind'] == '?' for p in out), sum(len(p['where']) == 1 and p['where'][0][1] == 1 for p in out)))
for i, p in enumerate(out): print('%3d %-4s %-8s %-28s | %s  =>  %s' % (i, p['name'], p['kind'], ','.join('%s:%d' % (f[:10], c) for f, c in p['where']) or 'NOT FOUND', p['old'][:70], p['new'][:60]))
