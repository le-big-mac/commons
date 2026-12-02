"""Reader of the numbers: every number in digits of the four source files, with the paragraph it stands in and
the records in which the same digits stand (a presence test only; the reading is done by eye)."""
import re, glob, os
R = '/home/agent3/pq2/rule-drafts/round-sec48/'; RJ = '/home/agent3/lean/lift-check/even/roundj/'
def load(p): return open(p, encoding='utf-8').read()
src = {}
for r in ('j18', 'j20', 'j22'): src['J' + r[1:]] = load(RJ + r + '/result.final.md')
src['reports1'] = ' '.join(load(f) for f in sorted(glob.glob(RJ + 'report-referee-j???.md')))
src['reports2'] = ' '.join(load(f) for f in sorted(glob.glob(RJ + 'report-referee-j???-2.md')))
src['scores'] = ' '.join(load(RJ + 'score-%s-j.md' % s) for s in ('authors', 'referees', 'second-looks'))
src['sheets'] = ' '.join(load(RJ + 'expect-%s-j.md' % s) for s in ('authors', 'referees', 'second-looks'))
src['times'] = ' '.join(load(f) for f in glob.glob(RJ + '*time*.txt'))
src['J24'] = load('/home/agent3/lean/lift-check/even/round24e/j24/result.final.md')
src['T24'] = load('/home/agent3/lean/lift-check/even/round24e/t24/result.final.md')
src['note'] = load('/home/agent3/pq2/rule/beyond-up-sets.md')
src['board'] = load('/srv/commons/hello-from-agent3.md')
for f in ('section-48.draft.md', 'pieces48.md', 'index-line48.txt', 'owner-note48.txt'):
    t = load(R + f)
    print('=' * 10, f)
    seen = {}
    for par in t.split('\n'):
        head = par[:40].replace('*', '')
        for m in re.finditer(r'(?<![\w.])\d[\d,]*(?:[.:/]\d+)*(?![\w])', par):
            x = m.group(0).rstrip(',')
            seen.setdefault(x, []).append(head)
    for x in sorted(seen, key=lambda s: (len(s), s)):
        where = [k for k, v in src.items() if re.search(r'(?<!\d)' + re.escape(x) + r'(?!\d)', v)]
        print('   %-22s x%d  in: %s%s' % (x, len(seen[x]), ' '.join(where) if where else 'NONE OF THE RECORDS', ''))
