"""reqs.py MODE : in each referee report (own words from '## Report ('), every heading, and under the headings that
speak of required changes the numbered items (first characters).  MODE: heads | items1 | items2 | itemsj"""
import sys, re, glob, os
R = '/home/agent3/lean/lift-check/even/round24e/'
roles = ['t24', 'r1644', 'r1464', 'r1284', 'r10104', 'r1266', 'r1086', 'r888', 'p24']
mode = sys.argv[1]
def files(kind):
    if kind == 1: return [R + 'report-referee-%s%s.md' % (r, x) for r in roles for x in 'ab']
    if kind == 2: return [R + 'report-referee-%s%s-2.md' % (r, x) for r in roles for x in 'ab']
    if kind == 'j': return [R + 'report-referee-j24%s%s.md' % (x, s) for s in ('', '-2', '-3') for x in 'ab']
def own(fn):
    t = open(fn, encoding='utf-8').read()
    i = t.find('## Report (')
    assert i >= 0, fn
    return t[i:]
if mode == 'heads':
    for kind in (1, 2, 'j'):
        for fn in files(kind):
            t = own(fn)
            hs = [l for l in t.split('\n') if l.startswith('#')]
            print(os.path.basename(fn), '|', ' || '.join(h[:70] for h in hs))
else:
    kind = {'items1': 1, 'items2': 2, 'itemsj': 'j'}[mode]
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 90
    tot = 0
    for fn in files(kind):
        t = own(fn)
        lines = t.split('\n')
        inreq = False; n = 0; out = []
        for l in lines:
            if l.startswith('#'):
                inreq = bool(re.search(r"[Rr]equired|Changes\s*$", l))
                out.append('   HEAD %s%s' % ('[REQ] ' if inreq else '', l[:110]))
                continue
            if inreq and re.match(r'\s*(\*\*)?\(?[A-Za-z]?\d+[a-z]?[.)]', l):
                n += 1
                out.append('      %2d: %s' % (n, l[:width]))
            elif inreq and l.strip() and not l.startswith(' '):
                out.append('      ..: %s' % l[:width])
        tot += n
        print('%s: %d numbered items under "required" headings' % (os.path.basename(fn), n))
        for o in out:
            if 'REQ' in o or o.startswith('      '): print(o)
    print('TOTAL', tot)
