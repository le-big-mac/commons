# Forty random systems (fixed seed) inside the hypotheses, on sets of odd numbers from {3, 5, 7, 9}, at most 12
# elements: Lean's count against my brute-force count, and the inequality (the family's count by the family's
# law, a route of my own: p flat with probability 2^-(p-2) independently, independent uniform signs).
# usage: random_systems.py lean OUT.lean
#        random_systems.py compare LEAN_RANDOM.out
import sys, re, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations, product
from fractions import Fraction
from systems import count, lean_set, lean_V

VS = [[3, 5], [3, 7], [5, 7], [3, 9], [3, 5, 7], [3, 5, 9], [3, 7, 9], [5, 7, 9], [3, 5, 7, 9]]


def fam_by_law(V):
    N = Fraction(0)
    for k in range(len(V) + 1):
        for F in combinations(V, k):
            pF = Fraction(1)
            for p in V:
                f = Fraction(1, 2 ** (p - 2))
                pF *= f if p in F else 1 - f
            for e in product((+1, -1), repeat=k):
                values = set()
                for j in range(1, k + 1, 2):
                    for idx in combinations(range(k), j):
                        values.add(sum(e[i] * F[i] for i in idx))
                N += pF * Fraction(1, 2 ** k) * len(values)
    return N


def systems():
    rng = random.Random(20261128)
    out = []
    for i in range(40):
        V = VS[i % len(VS)]
        lo = max(p - 1 for p in V)
        hi = min(12, sum(p - 1 for p in V))
        n = rng.randint(lo, hi)
        A = {p: sorted(rng.sample(range(n), p - 1)) for p in V}
        out.append(("R%02d" % (i + 1), n, V, A))
    return out


if sys.argv[1] == "lean":
    out = ["import Pnq.ShareDefs", "open Share", ""]
    for name, n, V, A in systems():
        f = "fun p => "
        for p in sorted(A):
            f += f"if p = {p} then {lean_set(A[p])} else "
        f += "∅"
        out.append(f'#eval ("{name}", count (E := Fin {n}) {lean_V(V)} ({f}), Fintype.card (Fin {n}))')
    open(sys.argv[2], "w").write("\n".join(out) + "\n")
elif sys.argv[1] == "compare":
    lean = {}
    for line in open(sys.argv[2]):
        m = re.match(r'\("(\w+)", (\d+), (\d+)\)', line.strip())
        if m:
            lean[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    diff = fails = equal = strict = shared = 0
    famN = {tuple(V): fam_by_law(V) for V in VS}
    for name, n, V, A in systems():
        mine = count(n, V, A)
        lc = lean.get(name, (None, None))
        same = (lc == (mine, n))
        diff += (not same)
        meets = [(p, q) for p, q in combinations(V, 2) if set(A[p]) & set(A[q])]
        shared += bool(meets)
        Nsys = Fraction(lc[0], 2 ** n) if lc[0] is not None else None
        Nfam = famN[tuple(V)]
        if Nsys is None or Nsys > Nfam:
            fails += 1
            verdict = "FAILS"
        elif Nsys == Nfam:
            equal += 1
            verdict = "equal"
        else:
            strict += 1
            verdict = "strict"
        print(name, "V =", V, "n =", n, "A =", A, "| pairs that meet:", len(meets), "| Lean", lc[0], "| mine", mine,
              "| same:", same, "| N =", Nsys, "| family", Nfam, "|", verdict)
    print("systems:", len(systems()), "; with a shared element:", shared, "; Lean differs from mine:", diff,
          "; inequality fails:", fails, "; equal:", equal, "; strict:", strict)
