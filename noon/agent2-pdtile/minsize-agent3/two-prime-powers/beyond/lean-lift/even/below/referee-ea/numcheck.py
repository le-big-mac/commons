"""Referee ea: the few numbers of the joining text that its words rest on, formed again (integers and fractions)."""
import re, hashlib, ast
from fractions import Fraction as F
from math import comb, isqrt
EV = "/home/agent3/lean/lift-check/even/"
def flat(p):
    with open(p, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())
def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
def share_up(x, m):  # x*sqrt(m)/2^m rounded up to five places: least k with (k/10^5)^2 * 4^m >= x^2 m
    num = x * x * m * 10**10; den = 4**m
    k = isqrt(num // den)
    while k * k * den < num: k += 1
    return k
# 1. T24's list against inputs200.out
t24 = flat(EV + "round24e/t24/result.final.md")
ms = re.findall(r"\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23", t24)
assert len(ms) == 1
b24 = [int(x) for x in ms[0].split(",")]
assert len(b24) == 23
with open(EV + "below/t200/inputs200.out", encoding="utf-8") as f:
    lines = f.read().split("\n")
l = [x for x in lines if x.startswith("T24 Given b ")]
assert len(l) == 1
d = ast.literal_eval(l[0][len("T24 Given b "):])
assert [d[r] for r in range(1, 24)] == b24
print("RESULT 1 asserted: the line 'T24 Given b' of inputs200.out equals the list of T24's final 'Given' at r = 1..23; sha256 of inputs200.out", sha(EV + "below/t200/inputs200.out")[:16])
b = {r: b24[r - 1] for r in range(1, 18)}
# 2. m <= 17
fail = [m for m in range(1, 18) if not b[m] ** 2 * m < 4 ** m]
ev = max((share_up(b[m], m), m) for m in range(2, 18, 2)); od = max((share_up(b[m], m), m) for m in range(1, 18, 2))
print("RESULT 2 m <= 17: failing", fail, "; largest share even", ev, "odd", od)
print("   Theorem Q of the text of 28 November as it quotes it (3/8 for m >= 3): 3/8 < 1/sqrt(m) exactly for m <=", max(m for m in range(3, 30) if 9 * m < 64), "; exact shares b(m)/2^m at 4, 6, 8:", [str(F(b[m], 2**m)) for m in (4, 6, 8)])
# 3. the two number files
for name, hx in (("circ", "6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3"), ("star", "aec8fde1a8c082778c691358c5937bcfaf8eaadec3a7a7b93b1ca7c3495d12c2")):
    p = EV + f"below/t200/numbers-200-{name}.tsv"
    assert sha(p) == hx
    rows = {}
    with open(p, encoding="utf-8") as f:
        for ln in f:
            if ln.startswith("#") or ln.startswith("size"): continue
            c = ln.rstrip("\n").split("\t")
            rows[int(c[0])] = c
    assert sorted(rows) == list(range(18, 201))
    ev_fail = [m for m in range(26, 201, 2) if not int(rows[m][3]) ** 2 * m < 4 ** m]
    od_fail = [r for r in range(19, 200, 2) if not int(rows[r][3]) ** 2 * r < 4 ** r]
    e18 = [(m, int(rows[m][3]), share_up(int(rows[m][3]), m), rows[m][10], rows[m][12]) for m in (18, 20, 22, 24)]
    mx = max((share_up(int(rows[m][3]), m), m) for m in range(26, 201, 2)); mo = max((share_up(int(rows[r][3]), r), r) for r in range(19, 200, 2))
    closes = [m for m in range(18, 201, 2) if rows[m][12] != "yes"]
    sh_diff = [m for m in range(18, 201, 2) if rows[m][10] != f"{share_up(int(rows[m][3]), m) / 1e5:.5f}"]
    print(f"RESULT 3 {name}: hash as T200 prints: asserted; even 26..200 failing {ev_fail} (sizes {len(range(26, 201, 2))}), largest share {mx}; odd 19..199 failing {od_fail} (sizes {len(range(19, 200, 2))}), largest {mo}")
    print(f"   {name}: 18..24 (m, b, my share, the file's share, the file's 'closes'): {e18}; even sizes 18..200 whose column 'closes' is not yes: {closes}; whose column 'share' differs from mine: {sh_diff}")
    if name == "circ": circ = rows
    else: star = rows
# 4. third column against sa's file
p = EV + "below/sa/np-star.tsv"
print("RESULT 4 sha256 of sa's np-star.tsv:", sha(p)[:16], "(T200's (3*) prints 30dbbb8e68a53efb…)")
sa = {}
with open(p, encoding="utf-8") as f:
    head = None
    for ln in f:
        if ln.startswith("#"): continue
        c = ln.rstrip("\n").split("\t")
        if head is None and not c[0].strip().isdigit(): head = c; continue
        sa[int(c[0])] = c
print("   columns 2 and 19 of its head:", head[1], "|", head[18])
d1 = [m for m in range(26, 201, 2) if int(circ[m][2]) != int(sa[m][18])]
d2 = [m for m in range(26, 201, 2) if int(star[m][2]) != int(sa[m][1])]
print("   third column of the circ file against column 19, differing at", d1, "; of the star file against column 2, differing at", d2)
# 5. constants, with 3.1415926535 < pi < 3.1415926536
# (5/4)^2 * 2/pi < 0.997356^2 ; (3/4)^2 * 2/pi <= 0.598414^2
lo = F(31415926535, 10**10)
print("RESULT 5 (25/16)*(2/pi) < 0.997356^2:", F(25, 16) * 2 / lo < F(997356, 10**6) ** 2, "; with 0.99736:", F(25, 16) * 2 / lo < F(99736, 10**5) ** 2, "; (9/16)*(2/pi) < 0.598414^2:", F(9, 16) * 2 / lo < F(598414, 10**6) ** 2, "; < 0.598413^2:", F(9, 16) * 2 / lo < F(598413, 10**6) ** 2)
# 6. the two forms of the two texts of Theorem L: clauses (a), (b), (c)
for t, a0, a1 in (("l2a", "**(a) If r is even:", "for every even m > 200.**"), ("l2b", "- **(a) if r is even,", "which is not asked.)")):
    x = flat(EV + f"below/{t}/result.as-returned.md"); y = flat(EV + f"below/{t}/result.as-at-second-look.md")
    assert x.count(a0) == 1 and y.count(a0) == 1
    cx = x[x.index(a0): x.index(a1, x.index(a0)) + len(a1)]; cy = y[y.index(a0): y.index(a1, y.index(a0)) + len(a1)]
    print(f"RESULT 6 {t}: clauses (a), (b), (c) as returned equal those as at the second look:", cx == cy, len(cx))
