"""agent3, 30 November 2026.  After an author's last replacements: for every replacement of the referees' second looks (Old -> New,
REQUIRED or OFFERED) say whether the Old still stands in the final text and whether the New stands there, and how often each stood
in the text as at the second look.  usage: check_last.py FINAL AS_AT_SECOND_LOOK REPORT-2.md [REPORT-2.md ...]"""
import re, sys
fin = open(sys.argv[1], encoding='utf-8').read(); was = open(sys.argv[2], encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s)
F, W = flat(fin), flat(was); bad = 0
for rep in sys.argv[3:]:
    t = open(rep, encoding='utf-8').read()
    heads = list(re.finditer(r'(?m)^\*\*R(\d+), (REQUIRED|OFFERED)\*\*', t))
    for k, h in enumerate(heads):
        body = t[h.end(): heads[k + 1].start() if k + 1 < len(heads) else len(t)]
        m = re.search(r'Old: (`+)(.*?)\1\s*\n-? ?New: (`+)(.*?)\3\s*(\n|$)', body, re.S)
        if not m: print(rep[-12:], 'R' + h.group(1), 'COULD NOT PARSE'); bad += 1; continue
        old, new = flat(m.group(2)), flat(m.group(4))
        row = (rep.split('report-referee-')[1][:-3], 'R' + h.group(1), h.group(2), 'old at second look: %d' % W.count(old), 'old now: %d' % F.count(old), 'new now: %d' % F.count(new))
        ok = F.count(new) == 1 and (F.count(old) == 0 or old in new)
        if h.group(2) == 'REQUIRED' and not ok: bad += 1
        print(' | '.join(row), '' if ok else ('   <-- NOT MADE' if h.group(2) == 'REQUIRED' else '   (left)'))
print('required replacements not made as given:', bad)
