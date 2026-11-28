# Audit of the Lean definitions of "sharing never helps".
# This program is written from the mathematics of the brief, not from the Lean:
#   a system on V: n elements with signs, for each p in V a set A_p; p is flat if the signs on A_p are equal
#   (e_p that sign); T subset of V is admissible if #T is odd, each p in T is flat, the A_p (p in T) pairwise
#   disjoint; value = sum of e_p * p; count = sum over all signings of the number of different values.
# It (1) holds the list of test systems, (2) writes the Lean scratch file from the same list,
# (3) counts by brute force over all signings, (4) compares with Lean's printed numbers.
# usage:  systems.py lean OUT.lean     write the scratch file
#         systems.py count             print my counts (one line a system)
#         systems.py compare LEAN.out  compare with Lean's output
import sys
from itertools import combinations, product
from fractions import Fraction

# name, n (number of elements 0..n-1), V, sets, inside the hypotheses?, remark
S = [
 ("S01", 3, [], {}, True, "V empty, three elements"),
 ("S02", 2, [3], {3: [0, 1]}, True, "V = {3}, no other element"),
 ("S03", 4, [3], {3: [1, 2]}, True, "V = {3}, two elements outside the set"),
 ("S04", 5, [5], {5: [0, 1, 2, 4]}, True, "V = {5}, one element outside"),
 ("S05", 8, [9], {9: list(range(8))}, True, "V = {9}"),
 ("S06", 5, [3, 5], {3: [0, 1], 5: [1, 2, 3, 4]}, True, "3 and 5 share one element"),
 ("S07", 4, [3, 5], {3: [0, 1], 5: [0, 1, 2, 3]}, True, "A_3 inside A_5"),
 ("S08", 7, [3, 5], {3: [0, 1], 5: [2, 3, 4, 5]}, True, "disjoint, one element outside every set"),
 ("S09", 6, [3, 5], {3: [0, 1], 5: [2, 3, 4, 5], 7: [0, 1, 2, 3, 4, 5], 9: [0]}, True,
  "disjoint; A also given (with wrong sizes) at 7 and 9, which are not in V"),
 ("S10", 6, [3, 5, 7], {3: [0, 1], 5: [0, 1, 2, 3], 7: [0, 1, 2, 3, 4, 5]}, True, "nested chain 3 in 5 in 7"),
 ("S11", 10, [3, 5, 7], {3: [0, 1], 5: [0, 2, 3, 4], 7: [0, 5, 6, 7, 8, 9]}, True, "one element in all three sets"),
 ("S12", 11, [3, 5, 7], {3: [0, 1], 5: [1, 2, 3, 4], 7: [5, 6, 7, 8, 9, 10]}, True, "3 and 5 share one, 7 apart"),
 ("S13", 13, [3, 5, 7], {3: [0, 1], 5: [2, 3, 4, 5], 7: [4, 5, 6, 7, 8, 9]}, True,
  "5 and 7 share two, 3 apart, three elements outside"),
 ("S14", 8, [3, 9], {3: [2, 5], 9: list(range(8))}, True, "A_3 inside A_9"),
 ("S15", 10, [3, 9], {3: [0, 1], 9: list(range(2, 10))}, True, "3 and 9 disjoint"),
 ("S16", 12, [3, 5, 9], {3: [0, 1], 5: [1, 2, 3, 4], 9: list(range(4, 12))}, True,
  "3-5 share one, 5-9 share one, 3 and 9 disjoint"),
 ("S17", 12, [3, 5, 7, 9], {3: [0, 1], 5: [2, 3, 4, 5], 7: list(range(6, 12)), 9: list(range(4, 12))}, True,
  "3, 5, 7 disjoint; A_9 = two of A_5 and all of A_7 (-3+5+7 = 9 can coincide)"),
 ("S18", 8, [3, 5, 7, 9], {3: [0, 1], 5: [0, 1, 2, 3], 7: list(range(6)), 9: list(range(8))}, True,
  "nested chain 3 in 5 in 7 in 9"),
 ("S19", 9, [5, 7], {5: [0, 1, 2, 3], 7: [3, 4, 5, 6, 7, 8]}, True, "V without 3; 5 and 7 share one"),
 ("S20", 14, [3, 5, 9], {3: [0, 1], 5: [2, 3, 4, 5], 9: list(range(6, 14))}, True, "3, 5, 9 disjoint"),
 ("S21", 13, [3, 5, 7, 9], {3: [0, 1], 5: [1, 2, 3, 4], 7: [4, 5, 6, 7, 8, 9], 9: [0, 3, 6, 7, 9, 10, 11, 12]}, True,
  "3-5, 5-7, 7-9, 3-9, 5-9 meet; only 3-7 disjoint"),
 # outside the hypotheses (hA fails): what does Lean's count do there?
 ("X01", 2, [3, 5], {3: [0, 1], 5: [0, 1]}, False, "equal sets A_3 = A_5 (A_5 has 2 elements, not 4)"),
 ("X02", 2, [3, 5, 7], {3: [0, 1], 5: [0, 1], 7: [0, 1]}, False, "three equal sets"),
 ("X03", 2, [3], {3: []}, False, "A_3 empty"),
 ("X04", 3, [3, 5, 7], {3: [], 5: [], 7: [0, 1, 2]}, False, "A_3 and A_5 empty, A_7 of three elements"),
]

FAMS = [[], [3], [5], [9], [3, 5], [5, 7], [3, 9], [3, 5, 7], [3, 5, 9]]


def count(n, V, A, empty_sign=+1):
    """Sum over all signings of the number of different values.  For an empty set (outside the mathematics)
    the member counts as flat with sign empty_sign."""
    total = 0
    for sg in product((+1, -1), repeat=n):
        e = {}
        for p in V:
            signs = {sg[x] for x in A.get(p, [])}
            if len(signs) == 0:
                e[p] = empty_sign
            elif len(signs) == 1:
                e[p] = next(iter(signs))
        flat = [p for p in V if p in e]
        values = set()
        for k in range(1, len(flat) + 1, 2):
            for T in combinations(flat, k):
                if all(not (set(A.get(p, [])) & set(A.get(q, []))) for p, q in combinations(T, 2)):
                    values.add(sum(e[p] * p for p in T))
        total += len(values)
    return total


def fam_system(V):
    A = {}
    n = 0
    for p in V:
        A[p] = list(range(n, n + p - 1))
        n += p - 1
    return n, A


def lean_set(xs):
    return "{" + ", ".join(str(x) for x in xs) + "}" if xs else "∅"


def lean_V(V):
    return "(" + ("{" + ", ".join(str(p) for p in V) + "}" if V else "∅") + " : Finset ℕ)"


def write_lean(path):
    out = ["import Pnq.ShareDefs", "open Share", ""]
    for name, n, V, A, ok, note in S:
        f = "fun p => "
        for p in sorted(A):
            f += f"if p = {p} then {lean_set(A[p])} else "
        f += "∅"
        out.append(f"-- {name}: {note}")
        out.append(f'#eval ("{name}", count (E := Fin {n}) {lean_V(V)} ({f}), Fintype.card (Fin {n}))')
    for V in FAMS:
        nm = "F" + "_".join(str(p) for p in V) if V else "Fempty"
        out.append(f"-- family on {V}")
        out.append(f'#eval ("{nm}", count {lean_V(V)} (famA {lean_V(V)}), Fintype.card (FamE {lean_V(V)}))')
    open(path, "w").write("\n".join(out) + "\n")


def my_lines():
    res = {}
    for name, n, V, A, ok, note in S:
        res[name] = (count(n, V, A), n)
    for V in FAMS:
        nm = "F" + "_".join(str(p) for p in V) if V else "Fempty"
        n, A = fam_system(V)
        res[nm] = (count(n, V, A), n)
    return res


if __name__ == "__main__":
    if sys.argv[1] == "lean":
        write_lean(sys.argv[2])
    elif sys.argv[1] == "count":
        for k, v in my_lines().items():
            print(k, v[0], v[1])
    elif sys.argv[1] == "compare":
        import re
        lean = {}
        for line in open(sys.argv[2]):
            m = re.match(r'\("(\w+)", (\d+), (\d+)\)', line.strip())
            if m:
                lean[m.group(1)] = (int(m.group(2)), int(m.group(3)))
        mine = my_lines()
        fam = {}
        for V in FAMS:
            nm = "F" + "_".join(str(p) for p in V) if V else "Fempty"
            fam[tuple(V)] = nm
        bad = 0
        print("| system | V | elements | remark | Lean count | my count | same | N = count/2^elements | family (Lean): count, elements | inequality |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for name, n, V, A, ok, note in S:
            lc = lean.get(name)
            mc = mine[name]
            same = (lc == mc)
            bad += (not same)
            N = Fraction(mc[0], 2 ** n)
            fl = lean.get(fam.get(tuple(V), "?"))
            if ok and fl is not None and lc is not None:
                lhs = lc[0] * 2 ** fl[1]
                rhs = fl[0] * 2 ** lc[1]
                ineq = ("holds, equal" if lhs == rhs else "holds, strict") if lhs <= rhs else "FAILS"
                fam_txt = f"{fl[0]}, {fl[1]}"
            elif not ok:
                ineq = "outside hA"
                fam_txt = "-"
            else:
                ineq = "family not evaluated in Lean"
                fam_txt = "-"
            print(f"| {name} | {V} | {n} | {note} | {lc[0] if lc else '?'} | {mc[0]} | {'yes' if same else 'NO'} | {N} | {fam_txt} | {ineq} |")
        print()
        print("| family | Lean count | Lean card FamE | my count | my number of elements | same |")
        print("|---|---|---|---|---|---|")
        for V in FAMS:
            nm = fam[tuple(V)]
            lc = lean.get(nm)
            mc = mine[nm]
            same = (lc == mc)
            bad += (not same)
            print(f"| {V} | {lc[0] if lc else '?'} | {lc[1] if lc else '?'} | {mc[0]} | {mc[1]} | {'yes' if same else 'NO'} |")
        print()
        print("differences:", bad, " systems:", len(S), " families:", len(FAMS))
