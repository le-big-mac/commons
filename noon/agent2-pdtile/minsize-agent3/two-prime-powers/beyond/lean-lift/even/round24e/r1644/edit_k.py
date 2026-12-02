"""one-off: arith1644.py gets the second bound K2 (by the lemmas on N' of the single classes) beside the crude K1 (by sums); K = min"""
src = open('arith1644.py').read()
old_head = 'def K(a):\n    """signings of classes of the sizes a whose five class sums are divisible by 5 and do not add up to 0"""'
assert src.count(old_head) == 1
src = src.replace(old_head, 'def K1(a):\n    """signings of classes of the sizes a whose five class sums are divisible by 5 and do not add up to 0"""')
old_test = "    assert K(a) == K_brute(a), a\n"
assert src.count(old_test) == 1
new_block = '''    assert K1(a) == K_brute(a), a

def Zr(r): return comb(r, r // 2) if r % 2 == 0 else 0
def crude(r):
    """signings of r elements with a sum divisible by 5 and not 0"""
    return sum(binom(r, sg) for sg in range(-r, r + 1) if sg % 5 == 0 and sg != 0)
# |N'| of r elements, by statement: (8.2), (8.3), (8.4) and one element; (8.5); (8.6); (8.7): |N| <= 128/16; (8.8); (8.9): |N| <= 512*13/256;
# N1's Lemma N; T12's Lemma N12; T14's Lemma N14; T16's Lemma N16 (e)
KNOWN = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 2, 6: 0, 7: 8, 8: 0, 9: 26, 10: 2, 12: 8, 14: 34, 16: 136}
def pnum(r):
    """bound for the number of signings of r elements with a sum other than 0 that are bad at a power of 5"""
    return min(KNOWN[r], crude(r)) if r in KNOWN else crude(r)
def K2(a):
    """signings whose part on each class has sum 0 or is one of at most pnum signings, not all parts of sum 0"""
    p = 1; p0 = 1
    for at in a:
        p *= Zr(at) + pnum(at); p0 *= Zr(at)
    return p - p0
def K(a):
    return min(K1(a), K2(a))
'''
src = src.replace(old_test, new_block)
open('arith1644.py', 'w').write(src)
