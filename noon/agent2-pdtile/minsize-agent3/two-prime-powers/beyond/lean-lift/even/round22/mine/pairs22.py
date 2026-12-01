"""agent3, 1 December 2026.  Round 22: the Old -> New pairs of the second-look reports of ONE text.
pairs2.read_pairs (round 20) reads the forms with backticks and the plain two-line form; this adds
    Old: X          (plain, possibly long, one paragraph)      and      A. Old: `X`
    New: Y                                                              → New: `Y`
and counts each Old in the text as frozen for the second looks (white space normalised).
usage: pairs22.py ROLE REF [REF ...]      e.g.  pairs22.py r1444 r1444a r1444b"""
import re, sys, os
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs, flat
HERE = os.path.expanduser('~/lean/lift-check/even/round22')
P5 = re.compile(r'(?m)^(?:\*\*)?(?:[A-Z]{0,2}\d{0,2}[.,]?\s*)?Old:\s*(`+)(.+?)\1\s*\n\s*→\s*New:\s*(`+)(.+?)\3\s*$', re.S)
P6 = re.compile(r'(?m)^[ \t]*(?:[-*] )?Old:[ \t]*(?!`)(\S[^\n]*)\n(?:\s*\n)?[ \t]*(?:[-*] )?(?:→\s*)?New:[ \t]*(?!`)(\S[^\n]*)$')
P8 = re.compile(r'(?m)^[^`\n]*?(REQUIRED|OFFERED)[^`\n]*?(`+)(.+?)\2\s*→\s*(`+)(.+?)\4\s*$')
P9 = re.compile(r'(?m)^[ \t]*(?:[-*] )?Old[ \t]+(`+)(.+?)\1[ \t]*\n[ \t]*(?:[-*] )?New[ \t]+(`+)(.+?)\3[ \t]*$', re.S)
def text(role): return open('%s/%s/result.as-at-second-look.md' % (HERE, role), encoding='utf-8').read()
def body_of(ref):
    t = open('%s/report-referee-%s-2.md' % (HERE, ref), encoding='utf-8').read(); k = t.find('## Report (the referee)'); return t[k:] if k >= 0 else t
def pairs_of(ref, role):
    path = '%s/report-referee-%s-2.md' % (HERE, ref); body = body_of(ref)
    pp = [(n, k, o, w, None) for n, k, o, w in read_pairs(path)]; have = {o for n, k, o, w, _ in pp}
    for pat, go, gn in ((P5, 2, 4), (P6, 1, 2), (P9, 2, 4)):
        for m in pat.finditer(body):
            o, w = flat(m.group(go)), flat(m.group(gn))
            if o in have: continue
            before = body[:m.start()]; near = before[-700:]
            ks = [x.group(0) for x in re.finditer(r'REQUIRED|OFFERED', near)] or [x.group(0) for x in re.finditer(r'REQUIRED|OFFERED', before)] or ['?']
            ns = re.findall(r'(?:^|\n)\**\s*([A-Z]{1,2}\d{0,2}|\d+)[.,: (]', near)
            pp.append((ns[-1] if ns else '?', ks[-1], o, w, m.start())); have.add(o)
    for m in P8.finditer(body):
        o, w = flat(m.group(3)), flat(m.group(5))
        if o in have: continue
        ns = re.findall(r'\*\*([A-Z]{1,2}\d{0,2}|\d+)[,.]', m.group(0)[:30])
        pp.append((ns[0] if ns else '?', m.group(1), o, w, m.start())); have.add(o)
    W = flat(text(role)); out = []
    for n, k, o, w, _ in pp:
        if W.count(o) == 0 and W.count(o.replace('\\*', '*')) == 1:      # the report escaped its asterisks
            o, w = o.replace('\\*', '*'), w.replace('\\*', '*')
        out.append(dict(ref=ref, name=n, kind=k, old=o, new=w, count=W.count(o), at=W.find(o)))
    return out
if __name__ == '__main__':
    role = sys.argv[1]
    for ref in sys.argv[2:]:
        pp = pairs_of(ref, role)
        print('%s: %d pairs (%d REQUIRED, %d OFFERED, %d ?)' % (ref, len(pp), sum(p['kind'] == 'REQUIRED' for p in pp), sum(p['kind'] == 'OFFERED' for p in pp), sum(p['kind'] == '?' for p in pp)))
        for p in pp: print('   %-4s %-8s count=%d  | %s  =>  %s' % (p['name'], p['kind'], p['count'], p['old'][:60], p['new'][:50]))
