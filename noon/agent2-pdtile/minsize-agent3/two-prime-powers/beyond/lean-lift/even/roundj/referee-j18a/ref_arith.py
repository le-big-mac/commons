# Referee j18a: every "a + b (+ ...) = c", "a·b = c", "a − b = c" and "x/y = u/v" that stands in the J18 text, formed again.
import re
from fractions import Fraction as Fr
t = " ".join(open("/home/agent3/lean/lift-check/even/roundj/j18/result.as-returned.md", encoding="utf-8").read().split())
n = bad = 0
seen = set()
for m in re.finditer(r"(?<![\w.,/^])(\d+(?:\s*[+·−]\s*\d+)+)\s*=\s*(\d+)(?![\d/^])", t):
    expr, rhs = m.group(1), int(m.group(2))
    e = expr.replace("·", "*").replace("−", "-")
    try: val = eval(e)
    except Exception: continue
    key = (expr.replace(" ", ""), rhs)
    n += 1
    if val != rhs:
        bad += 1; print("DIFFERENT:", expr, "=", rhs, "(formed:", val, ") …", t[max(0, m.start() - 80):m.end() + 40])
    seen.add(key)
print("sums and products of the form 'a op b … = c' in the J18 text: occurrences", n, "; different expressions", len(seen), "; that do not hold:", bad)
k = b2 = 0
for m in re.finditer(r"(\d+)/(\d+) = (\d+)/(\d+)", t):
    k += 1
    if Fr(int(m.group(1)), int(m.group(2))) != Fr(int(m.group(3)), int(m.group(4))): b2 += 1; print("DIFFERENT fraction:", m.group(0))
print("equal fractions 'x/y = u/v':", k, "; that do not hold:", b2)
# chains like "8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484" against the maxima named
print("E666 (7): sums", [8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484, 96 + 288, 96 + 456], "; largest", max([8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484, 96 + 288, 96 + 456]))
print("R10 Theorem R: sums", [544 + 82, 512 + 122, 482 + 140, 480 + 130, 484 + 140, 456 + 170], "; largest", max([544 + 82, 512 + 122, 482 + 140, 480 + 130, 484 + 140, 456 + 170]))
print("R14a Theorem R (ii):", 136 + 544, 136 + 32 + 512, "; 6006 + 2288 + 680 =", 6006 + 2288 + 680, "; (i):", 6006 + 136 + 2280 + 544)
print("R8: 7056 + 6·208 + 662 =", 7056 + 6 * 208 + 662, "; without P86′: 7056 + 6·224 + 662 =", 7056 + 6 * 224 + 662, "; 8984 − 7056 − 1344 =", 8984 - 7056 - 1344)
from math import comb
def E(p): return sum(comb(p[0], (p[0] + s) // 2) * comb(p[1], (p[1] + s) // 2) * comb(p[2], (p[2] + s) // 2) for s in range(-min(p), min(p) + 1, 2) if s != 0)
print("|E| by the formula of (R4): (14,2,2)", E((14, 2, 2)), "; (10,4,4)", E((10, 4, 4)), "; (8,6,4)", E((8, 6, 4)), "; (6,6,6)", E((6, 6, 6)), "; 2·C(14,8) =", 2 * comb(14, 8))
print("57604/262144 =", Fr(57604, 262144), "; 57898/262144 =", Fr(57898, 262144))
