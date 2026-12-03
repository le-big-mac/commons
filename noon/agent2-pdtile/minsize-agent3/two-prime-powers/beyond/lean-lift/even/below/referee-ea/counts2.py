"""Referee ea, second look: counts and assertions on the FINAL texts (line breaks taken out), and the comparisons of E3 formed again."""
import re, hashlib, ast
from fractions import Fraction as F
from math import comb, isqrt
EV = "/home/agent3/lean/lift-check/even/"
P = [("R", "below/r/result.final.md"), ("T200", "below/t200/result.final.md"), ("N", "below/n1/result.final.md"), ("L1", "below/l1/result.final.md"),
     ("T24", "round24e/t24/result.final.md"), ("T26", "below/t26/result.final.md"), ("R3", "root/three/result.md"),
     ("L2a", "below/l2a/result.final.md"), ("L2b", "below/l2b/result.final.md")]
def flat(p):
    with open(EV + p, encoding="utf-8") as f: return re.sub(r"\s+", " ", f.read())
T = {k: flat(v) for k, v in P}
E = flat("below/e/result.as-at-second-look.md")
seventeen = "0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394"
h_in = hashlib.sha256(open(EV + "below/t200/inputs200.out", "rb").read()).hexdigest()
claims = {
 seventeen: "R: 0, T200: 0, N: 0, L1: 0, T24: 2, T26: 1, R3: 0, L2a: 2, L2b: 2",
 "inputs200.out": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 5, L2b: 5",
 "β(m) < 1/√m": "R: 0, T200: 1, N: 1, L1: 0, T24: 0, T26: 4, R3: 2, L2a: 4, L2b: 1",
 "c_m ≤ β": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 0, L2b: 0",
 "c_m ≤ β(m)": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 0, L2b: 0",
 "β(m) ≤ (5/4)·c_m": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 2, L2b: 2",
}
for s, c in claims.items():
    mine = ", ".join(f"{k}: {T[k].count(s)}" for k, _ in P)
    print(f"RESULT {s[:40]!r}: equal to the text's list: {mine == c}; the text's list stands in the text: {c in E}; mine [{mine}]")
print("RESULT hash of inputs200.out", h_in[:16], "places in text a:", T["L2a"].count(h_in), "text b:", T["L2b"].count(h_in))
for k in ("L2a", "L2b"):
    print("RESULT", k, "final: places of '0.249169':", T[k].count("0.249169"), "'1.249170':", T[k].count("1.249170"), "'1/√r':", T[k].count("1/√r"), "'(U1)':", T[k].count("(U1)"), "'exactly c_m':", T[k].count("exactly c_m"), "'every even m ≥ 2':", T[k].count("every even m ≥ 2"), "'for every m ≥ 1':", T[k].count("for every m ≥ 1"))
    for m_ in re.finditer(re.escape("β(m) ≤ (5/4)·c_m"), T[k]):
        print("    ctx:", T[k][max(0, m_.start() - 90): m_.end() + 110])
# the block of text b's theorem in the joining text: does it hold 'inputs200'?
i = E.index("> **Theorem L (wide form).**"); j = E.index("which is not asked.)", i)
print("RESULT text b's theorem block as quoted holds 'inputs200':", "inputs200" in E[i:j], "; text a's block:", "inputs200.out" in E[E.index("> **Theorem L (the wide form).**"): E.index("for every even m > 200.**", E.index("> **Theorem L (the wide form).**"))])
# clauses as returned against final
for t, a0, a1 in (("l2a", "**(a) If r is even:", "for every even m > 200.**"), ("l2b", "- **(a) if r is even,", "which is not asked.)")):
    x = flat(f"below/{t}/result.as-returned.md"); y = flat(f"below/{t}/result.final.md")
    assert x.count(a0) == 1 and y.count(a0) == 1
    cx = x[x.index(a0): x.index(a1, x.index(a0)) + len(a1)]; cy = y[y.index(a0): y.index(a1, y.index(a0)) + len(a1)]
    assert cx == cy
    print(f"RESULT {t}: clauses (a), (b), (c) as returned equal the final ones: asserted ({len(cx)} characters)")
# numbers
t24 = T["T24"]; ms = re.findall(r"\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23", t24); assert len(ms) == 1
b24 = [int(x) for x in ms[0].split(",")]; assert len(b24) == 23
def rows(name):
    r = {}
    with open(EV + f"below/t200/numbers-200-{name}.tsv", encoding="utf-8") as f:
        for ln in f:
            if ln.startswith("#") or ln.startswith("size"): continue
            c = ln.rstrip("\n").split("\t"); r[int(c[0])] = c
    return r
circ, star = rows("circ"), rows("star")
def b_of(tab, m): return b24[m - 1] if m <= 17 else int(tab[m][3])
assert [b_of(circ, r) for r in range(18, 24)] == [59092, 65832, 224768, 249772, 861204, 953916]
assert b24[17:23] == [57604, 65526, 219190, 248462, 836930, 947100]
assert all(b_of(circ, r) >= b24[r - 1] for r in range(18, 24))
print("RESULT the six pairs at 18..23 (T24's 'Given' and T200's file) as the text has them, each table number at least T24's: asserted")
def up(num, den, places):  # num/den rounded up at the given number of decimals
    k = (num * 10**places) // den
    if k * den < num * 10**places: k += 1
    return k
for name, tab in (("circ", circ), ("star", star)):
    f1 = [m for m in range(1, 201) if not b_of(tab, m)**2 * m * 10**12 < 997356**2 * 4**m]
    f1b = [m for m in range(1, 201) if not b_of(tab, m)**2 * m * 10**12 < 997355**2 * 4**m]
    f2 = [m for m in range(2, 201, 2) if not 4 * (b_of(tab, m) - comb(m, m // 2)) <= comb(m, m // 2)]
    ex = max((F(b_of(tab, m) - comb(m, m // 2), comb(m, m // 2)), m) for m in range(2, 201, 2))
    f3 = [m for m in range(1, 200, 2) if not b_of(tab, m)**2 * m * 10**12 < 598414**2 * 4**m]
    f4 = [m for m in range(1, 200, 2) if not 5 * b_of(tab, m) <= 4 * comb(m, m // 2)]
    eq = [m for m in range(1, 200, 2) if 5 * b_of(tab, m) == 4 * comb(m, m // 2)]
    print(f"RESULT {name}: (i) b²·m·10^12 < 997356²·4^m, m = 1..200, failing {f1} (with 997355 failing at {f1b}); (ii) 4(b − Z) ≤ Z, even m ≤ 200, failing {f2}; largest excess rounded up {up(ex[0].numerator, ex[0].denominator, 6)} at {ex[1]}; odd: 598414 failing {f3}; 5b ≤ 4M failing {f4}, equality at {eq}")
lo, hi = F(31415926535, 10**10), F(31415926536, 10**10)
print("RESULT (25/16)(2/π) < 0.997356² with π > 3.1415926535:", F(25, 16) * 2 / lo < F(997356, 10**6)**2, "; (25/16)(2/π) > 0.997355² with π < 3.1415926536:", F(25, 16) * 2 / hi > F(997355, 10**6)**2, "; < 0.99736²:", F(25, 16) * 2 / lo < F(99736, 10**5)**2)
print("RESULT (3/8)²·m < 1 at 4, 6, 8:", [9 * m < 64 for m in (4, 6, 8)], "; Theorem Q's exact values 1/4, 3/8, 1/4, 11/32, 7/32, 39/128 times 2^m equal b(3..8):", [F(a, b) * 2**m for (a, b), m in zip([(1, 4), (3, 8), (1, 4), (11, 32), (7, 32), (39, 128)], range(3, 9))] == b24[2:8])
