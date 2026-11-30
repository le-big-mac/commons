def sub(p, old, new, cnt=1):
    t = open(p).read(); assert t.count(old) == cnt, (p, old[:60], t.count(old)); open(p, 'w').write(t.replace(old, new))
sub('met864b.py', "    for f in ('c-%s.out' % tag, 'c2-%s.out' % tag):", "    for f in ['c-%s.out' % tag, 'c2-%s.out' % tag] + ([] if tag == '102222' else ['c3-%s.out' % tag]):")
sub('met864b.py', "    cl[s] = (runs[0][0] + runs[1][0], runs[0][1] + runs[1][1], runs[0][2], top[3], top[4], top[5])", "    cl[s] = (sum(r[0] for r in runs), sum(r[1] for r in runs), runs[0][2], top[3], top[4], top[5])")
sub('met864b.py', "(`climb864.py` and `climb864b.py` together, the structure of 5 held, Z_525, the SUM", "(`climb864.py` and `climb864b.py` together, the structure of 5 held, Z_525 and for the two last structures also Z_105, the SUM")
sub('fill0.py', "climbmax(['c-66222.out', 'c2-66222.out']), climbmax(['c-84222.out', 'c2-84222.out'])", "climbmax(['c-66222.out', 'c2-66222.out', 'c3-66222.out']), climbmax(['c-84222.out', 'c2-84222.out', 'c3-84222.out'])")
print('ok')
