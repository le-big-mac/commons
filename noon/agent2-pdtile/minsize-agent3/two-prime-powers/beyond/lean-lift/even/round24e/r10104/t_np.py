"""R10104: for a class U of ten elements with a first split (c1, c2, c3) at level j_U, the largest number, over all
residues modulo 5 of its elements, of signings of U that are bad at 3^(j_U)*5 and NOT bad at 5.  (These are partners,
in the sense of step (b) of case (K2) of Lemma A1010, of a signing of N'(Y) that is bad at 5, when j_U < j_Y.)
A signing is bad at 3^(j_U)*5 exactly if the three slices of the classes at a root y of order 5 are equal (Lemma T),
and bad at 5 exactly if the slices add up to 0; a slice is an integer vector of length 5 modulo (1,1,1,1,1) (the only
relation among the fifth roots of unity).  The count depends only on the multiset of residues of each class, so the
search over all structures is exhaustive.  A count, by hand formula; used only to BUILD a pair (t_built10.py, b12).
usage: t_np.py"""
import itertools


def slices(res):
    """dictionary: normalised slice -> number of signings of the class with these residues"""
    d = {}
    for sg in itertools.product((1, -1), repeat=len(res)):
        v = [0] * 5
        for s, r in zip(sg, res): v[r] += s
        key = tuple(x - v[4] for x in v[:4])
        d[key] = d.get(key, 0) + 1
    return d


def best(split):
    tabs = [{m: slices(m) for m in itertools.combinations_with_replacement(range(5), c)} for c in split]
    top = (-1, None); const = None; cnt = 0
    for a, da in tabs[0].items():
        for b, db in tabs[1].items():
            for c, dc in tabs[2].items():
                cnt += 1
                t = sum(nb * da.get(k, 0) * dc.get(k, 0) for k, nb in db.items() if any(k))
                if t > top[0]: top = (t, (a, b, c))
                if set(a) | set(b) | set(c) == {0}: const = t
    return top, const, cnt


if __name__ == '__main__':
  for split in ((6, 2, 2), (4, 4, 2)):
    top, const, cnt = best(split)
    print('first split %s: %d structures of residues modulo 5 (a multiset for each class), all tried; the largest number of signings bad at 3^j*5 and not at 5 is %d, at the residues %s; with all residues equal it is %d' % (split, cnt, top[0], top[1], const))
