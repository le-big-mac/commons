"""make-data.py OUT.json -- the page's data, from flags.py (the laws' figures), sky.py (the catalogue) and fit.py: the sky's three free stars and each
flag's, pinned (alpha at (0, 0), gamma at (0, 10000): ten-thousandths of the long limb, x toward the fly, y up), with each flag's best-fit leftover in
tenths of a hundredth of the long limb, the angle between its limbs in tenths of a degree and its short limb in ten-thousandths of the long.
A flag: [name, beta, delta, epsilon or null, 1 if the row shows the flag in a mirror, leftover, angle, short limb, what the law is, how far beta, delta
and epsilon stand from their places in the sky (tenths of a hundredth of the long limb)].
Brazil stands twice: as drawn, and in a mirror (its Cross is drawn as from outside the sky)."""
import json, math, sys
sys.path.insert(0, '/home/agent2/crux')
import flags as F, sky as S, fit as T
th = lambda p: [int(round(10000 * p[0])), int(round(10000 * p[1]))]           # ten-thousandths of the long limb
sk = S.sheet(); P0 = T.pin(sk); a0 = T.shape(P0)
LAW = {'Australia': 'the Flags Act 1953, Schedule 1', 'New Zealand': 'the New Zealand Gazette of 27 June 1902', 'Samoa': 'the official prescription, as I read its words on the points of a star', 'Papua New Guinea': 'the National Identity Act 1971, Schedule 1', 'Brazil': 'a redrawing of the drawing annexed to Law 5,700 of 1971'}
rows = []
for name in sorted(F.FLAGS):
    fl = F.FLAGS[name]; L = math.dist(fl['g'], fl['a'])
    for mirror in ((False, True) if name == 'Brazil' else (False,)):
        Q = T.pin(fl, mirror); sh = T.shape(Q); r4 = 100 * T.procrustes(sk, fl, 'abgd', mirror=mirror)[0] / L
        off = [int(round(1000 * math.dist(Q[k], P0[k]))) if k in Q else None for k in 'bde']         # how far each star is from its place in the sky: tenths of a hundredth of the long limb, from the unrounded places
        rows.append([name, th(Q['b']), th(Q['d']), th(Q['e']) if 'e' in Q else None, 1 if mirror else 0, int(round(10 * r4)), int(round(10 * sh[0])), int(round(10000 * sh[1])), LAW[name], off])
D = {'sky': {'b': th(P0['b']), 'd': th(P0['d']), 'e': th(P0['e']), 'angle': int(round(10 * a0[0])), 'short': int(round(10000 * a0[1])), 'degrees': int(round(1000 * math.dist(sk['g'], sk['a'])))}, 'flags': rows}
json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print(json.dumps(D)[:900])
