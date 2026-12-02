# Referee z20a: a control for Lemma D.  R16a's two multisets of its Lemma I20 (c) (first split (16,2,2) on Z_15015; (H) does not hold: a class of
# fifteen modulo 5): is c -> (c|C_16, -c|P) one-to-one on Y_E(C) there?  (The text: "whether that is so on Y_E there I did not check".)
import numpy as np
import zdef, parts
rng = np.random.default_rng(3)
BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
BY = [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]
for name, C in (("B_X", BX), ("B_Y", BY)):
    n = 15015
    P = zdef.zparts(C, n, rng); res = parts.parts3(C, n, P); K = res['K']
    c5 = sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True)
    out = []
    for lab, S in (("Y_E", res['YE']), ("Y_5 (not of the kind E)", res['Y5']), ("Y", res['YE'] + res['Y5'])):
        for t in (1, 2):
            imgs = set()
            for c in S:
                sg = zdef.signs_of([c], 20)[0]
                imgs.add(tuple(int(sg[x]) for x in K[0]) + tuple(-int(sg[x]) for x in K[t]))
            out.append("%s: %d signings, %d different (c|C_16, -c|%s)" % (lab, len(S), len(imgs), "P" if t == 1 else "P'"))
    print("%s on Z_%d: classes modulo 5 %s (H fails); %s; %s" % (name, n, c5, parts.line3(res), "; ".join(out)))
