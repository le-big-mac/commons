# Reader, eleventh look: the reader's T, T0 and coefficients against the author's record (POLY.json written by
# long_check_b.py), value by value.
# usage: python -I -B rdr11_compare.py FILE.json POLY.json [FILE.json POLY.json ...]
import sys, os, json
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr11_long as L
args = sys.argv[1:]
for path, pj in zip(args[0::2], args[1::2]):
    try:
        D, K, U, T, T0, poly = L.check(path)
    except AssertionError as e:
        print("%s: the reader's check refuses it (%s); the author's record %s" % (os.path.basename(path), str(e)[:90], "is there" if os.path.exists(pj) else "is not there")); continue
    if not os.path.exists(pj):
        print("%s: the reader's check takes it; the author's wrote no record" % os.path.basename(path)); continue
    P = json.load(open(pj))
    tT = {(a, tuple(w)): v for a, w, v in P["T"]}; tT0 = {tuple(t): v for t, v in P["T0"]}
    tc = {tuple(int(ch) for ch in k): Fr(v[0], v[1]) for k, v in P["coef"].items()}
    mine = {k: Fr(v, K) for k, v in poly.items()}
    sameT = sum(1 for k in T if tT.get(k) == T[k]); sameT0 = sum(1 for k in T0 if tT0.get(k) == T0[k])
    samec = all(tc.get(k, Fr(0)) == mine[k] for k in mine) and all(k in mine for k in tc)
    c0 = mine[()]
    print("%s: D %s, K %s; T the same in %d of %d classes (the author's record has %d); T0 the same in %d of %d types (the author's has %d); the eight coefficients the same fractions: %s; the constant %s (numerator of %d digits, denominator of %d digits)" % (
        os.path.basename(path), "the same" if P["D"] == D else "DIFFERENT", "the same" if P["K"] == K else "DIFFERENT", sameT, len(T), len(tT), sameT0, len(T0), len(tT0), samec, L.cut(c0, 12), len(str(c0.numerator)), len(str(c0.denominator))), flush=True)
