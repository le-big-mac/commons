"""agent3, 30 November 2026.  Round 23: the Old -> New pairs of the second-look reports.
pairs2.read_pairs reads the forms of round 20; this adds the one-line plain form
    REQUIRED: Old: X → New: Y      (no backticks; T23b's second look)
and finds for each pair the ONE text in which its Old stands exactly once.
usage: pairs23.py            (prints, for each second-look report present, its pairs with kind, target file and count)"""
import re, sys, os, glob
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs, flat
HERE = os.path.expanduser('~/lean/lift-check/even/round23')
TEXTS = ['t23', 'k23', 'o23', 'n22']
OWN = {'t23a': 't23', 't23b': 't23', 't23c': 't23', 'k23': 'k23', 'o23': 'o23', 'n22': 'n22'}
P4 = re.compile(r'(?m)^(REQUIRED|OFFERED): Old: ([^`\n][^\n]*?) → New: ([^\n]*)$')
def text(t): return open('%s/%s/result.as-at-second-look.md' % (HERE, t), encoding='utf-8').read()
def occurrences(old, body):
    # white space in the report is normalised; count in the text with white space normalised too
    return flat(body).count(flat(old))
def pairs_of(ref):
    path = '%s/report-referee-%s-2.md' % (HERE, ref)
    pp = read_pairs(path)
    raw = open(path, encoding='utf-8').read()
    have = {o for n, k, o, w in pp}
    for m in P4.finditer(raw):
        o, w = flat(m.group(2)), flat(m.group(3))
        if o not in have: pp.append(('?', m.group(1), o, w)); have.add(o)
    out = []
    for n, k, o, w in pp:
        where = [t for t in TEXTS if occurrences(o, text(t)) == 1]
        counts = {t: occurrences(o, text(t)) for t in TEXTS}
        out.append(dict(name=n, kind=k, old=o, new=w, where=where, counts=counts))
    return out
if __name__ == '__main__':
    for ref in OWN:
        if not os.path.exists('%s/report-referee-%s-2.md' % (HERE, ref)): print(ref, ': not back'); continue
        pp = pairs_of(ref)
        print('%s: %d pairs (%d REQUIRED, %d OFFERED, %d ?)' % (ref, len(pp), sum(p['kind'] == 'REQUIRED' for p in pp), sum(p['kind'] == 'OFFERED' for p in pp), sum(p['kind'] == '?' for p in pp)))
        for p in pp:
            print('   %-5s %-8s own=%d %s  | %s' % (p['name'], p['kind'], p['counts'][OWN[ref]], {t: c for t, c in p['counts'].items() if c and t != OWN[ref]} or '', p['old'][:70]))
