# second look, point 2: the author's multisets of seventeen and nineteen elements (built from my description) through
# my own program of the first look (rbcore.analyze: every signing, every divisor)
import rbcore as C
base = [15 * k for k in range(7)] + [1 + 21 * k for k in range(5)] + [2 + 21 * k for k in range(5)]
todo = [('(7,5,5): 15k; 1 + 21k; 2 + 21k', base),
        ('(9,5,5): with 0, 0 more', base + [0, 0]),
        ('(7,7,5): with 1, 1 more', base + [1, 1])]
for name, B in todo:
    st = C.Stats()
    C.analyze(105, B, st, name)
    assert not st.viol
    print(name, ':', len(B), 'elements; violations 0 (asserted)')
    for key in sorted(st.d):
        if key.startswith('(D2) rule D') and 'three odd' in key or key.startswith("S' against the bound of (D3), Given") or key.startswith('(O6) os, three odd'):
            e = st.d[key]
            print('    %s | %s' % (key, '-' if e[2] is None else '%d / %s' % (e[2][0], e[2][1])))
