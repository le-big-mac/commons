# Second look, point 3: the text as returned against the text as revised: the theorem's clauses, the quoted
# output blocks, and every decimal and every whole number of parts 3 to 7, part by part (multisets).
import re
from collections import Counter
B = '/home/agent3/lean/lift-check/even/below/l2b/'
old = open(B + 'result.as-returned.md').read().split('\n')
new = open(B + 'result.as-at-second-look.md').read().split('\n')
def parts(lines):
    idx = [(i, l) for i, l in enumerate(lines) if re.match(r'^##+ ', l)]
    out = {}
    for j, (i, l) in enumerate(idx):
        end = idx[j + 1][0] if j + 1 < len(idx) else len(lines)
        key = re.match(r'^##+ ([0-9.]+)', l).group(1).rstrip('.')
        out[key] = '\n'.join(lines[i:end])
    return out
po, pn = parts(old), parts(new)
print('parts as returned:', sorted(po)); print('parts as revised:', sorted(pn))
# the theorem's clauses
def clauses(p):
    return [l for l in p.split('\n') if re.match(r'^- \*\*\((a|b|c)\)', l)]
co, cn = clauses(po['2']), clauses(pn['2'])
print('theorem: clause lines (a), (b), (c): %d as returned, %d as revised; equal word for word: %s' % (len(co), len(cn), co == cn))
lo = [l for l in po['2'].split('\n') if l.startswith('*No numbered hypothesis.*')]; ln = [l for l in pn['2'].split('\n') if l.startswith('*No numbered hypothesis.*')]
print('the line "No numbered hypothesis. Let n be odd ...": equal: %s' % (lo == ln and len(lo) == 1))
# quoted output blocks
def blocks(lines):
    out = []; cur = None
    for l in lines:
        if l.strip().startswith('```'):
            if cur is None: cur = []
            else: out.append('\n'.join(cur)); cur = None
        elif cur is not None: cur.append(l)
    return out
bo, bn = blocks(old), blocks(new)
print('quoted output blocks: %d as returned, %d as revised; the blocks as returned found unchanged among the revised: %d' % (len(bo), len(bn), sum(1 for b in bo if b in bn)))
tot_rm = Counter(); tot_ad = Counter()
for key in ['3', '3.0', '3.1', '3.2', '3.3', '3.4', '4', '5', '6', '7']:
    o, n = po[key], pn[key]
    do = Counter(re.findall(r'(?<![\d.])\d+\.\d+(?![\d])', o)); dn = Counter(re.findall(r'(?<![\d.])\d+\.\d+(?![\d])', n))
    io = Counter(re.findall(r'(?<![\d.,/])\d{3,}(?![\d.])', o)); in_ = Counter(re.findall(r'(?<![\d.,/])\d{3,}(?![\d.])', n))
    rmd = do - dn; add = dn - do; rmi = io - in_; adi = in_ - io
    tot_rm += rmd; tot_rm += rmi; tot_ad += add; tot_ad += adi
    print('part %s: decimals %d -> %d (distinct %d -> %d); fewer in the revision: %s; whole numbers of three or more digits %d -> %d; fewer in the revision: %s'
          % (key, sum(do.values()), sum(dn.values()), len(do), len(dn), dict(rmd), sum(io.values()), sum(in_.values()), dict(rmi)))
    print('      decimals added: %s' % dict(add))
    print('      whole numbers added: %s' % dict(adi))
print('over parts 3 to 7: numbers with fewer occurrences in the revision:', dict(tot_rm))
# lines of parts 3.0 to 3.4 as returned that are not in the revision word for word
for key in ['3.0', '3.1', '3.2', '3.3', '3.4', '4', '5', '6', '7']:
    ol = [l for l in po[key].split('\n') if l.strip()]; nl = set(pn[key].split('\n'))
    ch = [l for l in ol if l not in nl]
    print('part %s: lines as returned %d; not found word for word in the revision: %d' % (key, len(ol), len(ch)))
    for l in ch:
        print('      CHANGED LINE begins: %s' % l[:110])
print('RESULT cmpnum_c done')
