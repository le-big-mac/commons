"""The combination's five 'Given' lines for role P2, and section 29's quotations about P2, word for word against the records."""
import re, os
K = os.path.expanduser('~/lean/lift-check/even/kpairs/')
R = lambda p: open(p, encoding='utf-8').read()
fin = R(K + 'p2/result.final.md'); comb = R(K + 'combination-pairs.md')
r1 = R(K + 'report-referee-p2.md'); r2 = R(K + 'report-referee-p2-2.md')
blk = comb[comb.index('**Role P2 (`p2/result.final.md`).**'):comb.index('**Role P3 (`p3/result.final.md`).**')]
for ln in [l for l in blk.split('\n') if l.startswith('- *')]:
    body = ln[ln.index('*Given:*'):]
    hits = [i + 1 for i, l in enumerate(fin.split('\n')) if body in l]
    print('combination Given line found in final text at lines', hits, '|', ln[:40])
sec = R(os.path.expanduser('~/pq2/rule-drafts/round-K/reader-tools/section-29.as-read.md.txt'))
st = sec.index('- *Role P2\'s referee*'); en = sec.index('- *Role P3\'s referee*')
para = sec[st:en]
strip = lambda s: s.replace('**', '')
for q in re.findall(r'"([^"]+)"', para):
    print('quote: first report %d, second report %d, final text %d | %s' % (strip(r1).count(q), strip(r2).count(q), strip(fin).count(q), q[:90]))
for q in ['the exact value of K′; a recursion through the first layer of the least prime', 'the hypotheses H(q, c_q) named in each line; beyond them only what Theorem 1 is given, with M_d in place of N_d']:
    print('quote in final text: %d | %s' % (fin.count(q), q[:80]))
for n in ['1,961', '904', '5,772,622', '1/8', '1/16', '1.009809', '1.009281', '1.009271', '0.000946710', '0.0088', '1/2048', '1/256', '4097/16777216', '4097/8388608', '1/1024', '264321/262144', '1.0088354247']:
    print('%-16s first report %d, second report %d, final text %d' % (n, r1.count(n), r2.count(n), fin.count(n)))
