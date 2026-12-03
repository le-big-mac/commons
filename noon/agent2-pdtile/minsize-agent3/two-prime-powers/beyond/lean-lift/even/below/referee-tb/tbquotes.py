# tbquotes.py : every block quotation ("> ...") of the text and every piece in double quotes of the theorem's "Given":
# is it, piece by piece, in one of the source texts?
import re
E = '/home/agent3/lean/lift-check/even/'
src = {'R': E + 'below/r/result.final.md', 'J': E + 'below/j/result.final.md', 'T24': E + 'round24e/t24/result.final.md',
       'J24': E + 'round24e/j24/result.final.md', 'J18': E + 'roundj/j18/result.final.md', 'J20': E + 'roundj/j20/result.final.md',
       'J22': E + 'roundj/j22/result.final.md', 'brief': E + 'below/brief-below-t26.md'}
S = {k: open(v, encoding='utf-8').read() for k, v in src.items()}
txt = open(E + 'below/t26/result.as-returned.md', encoding='utf-8').read()
lines = txt.split('\n')
nq = 0; bad = 0
for i, l in enumerate(lines, 1):
    if l.startswith('> '):
        nq += 1
        body = l[2:]
        pieces = [p.strip() for p in body.split('[…]')]
        for p in pieces:
            where = [k for k in S if p in S[k]]
            if not where:
                # try without leading list mark
                p2 = p[2:] if p.startswith('- ') else p
                where = [k for k in S if p2 in S[k]]
            if not where:
                bad += 1
            print('line %d: %d chars: %s | %s' % (i, len(p), where or 'NOT FOUND', p[:70].replace('\n', ' ')))
print('block quotations:', nq, 'pieces not found:', bad)
# the Given of the theorem: pieces in “ ” or " "
start = txt.index('**Theorem T26.** *Given')
end = txt.index('*No numbered hypothesis.')
g = txt[start:end]
qs = re.findall(r'"([^"]{25,})"', g)
print('quoted pieces in the Given (25 characters or more):', len(qs))
for q in qs:
    where = [k for k in S if q in S[k]]
    print('  ', where or 'NOT FOUND', '|', q[:90])
