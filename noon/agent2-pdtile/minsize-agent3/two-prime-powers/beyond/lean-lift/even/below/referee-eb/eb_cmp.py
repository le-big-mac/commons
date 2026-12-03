# clauses (a), (b), (c) of Theorem L: as returned against revised, in both texts
import re
E = '/home/agent3/lean/lift-check/even/below/'
for t in ('l2a', 'l2b'):
    A = open(E + t + '/result.as-returned.md', encoding='utf-8').read().split('\n')
    B = open(E + t + '/result.md', encoding='utf-8').read().split('\n')
    for key in ('(a) ', '(b) ', '(c) So'):
        la = [l for l in A if re.match(r'^(- )?\*\*' + re.escape(key), l)]
        lb = [l for l in B if re.match(r'^(- )?\*\*' + re.escape(key), l)]
        print(t, key, 'lines as returned', len(la), 'revised', len(lb), 'equal:', la == lb)
    ja = [l for l in A if 'for every even m ≥ 26' in l and ('Remark (a joining' in l or 'With T200' in l)]
    jb = [l for l in B if 'for every even m ≥ 26' in l and ('Remark (a joining' in l or 'With T200' in l)]
    print(t, 'joining sentence equal:', ja == jb, len(ja), len(jb))
    if ja != jb:
        print('   as returned:', ja[0][:300]); print('   revised:    ', jb[0][:300])
