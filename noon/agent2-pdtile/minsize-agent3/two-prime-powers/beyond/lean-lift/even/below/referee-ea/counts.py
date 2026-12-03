"""Referee ea: the counts of places that the joining text prints, formed again (line breaks taken out)."""
import re
EV = "/home/agent3/lean/lift-check/even/"
P = [("R", "below/r/result.final.md"), ("T200", "below/t200/result.final.md"), ("N", "below/n1/result.final.md"), ("L1", "below/l1/result.final.md"),
     ("T24", "round24e/t24/result.final.md"), ("T26", "below/t26/result.final.md"), ("R3", "root/three/result.md"),
     ("L2a", "below/l2a/result.as-returned.md"), ("L2b", "below/l2b/result.as-returned.md")]
T = {}
for k, v in P:
    with open(EV + v, encoding="utf-8") as f:
        T[k] = re.sub(r"\s+", " ", f.read())
claims = {
 "largest share of bad signings": "R: 0, T200: 1, N: 0, L1: 0, T24: 0, T26: 1, R3: 0, L2a: 1, L2b: 1",
 "4046, 4654": "R: 0, T200: 0, N: 0, L1: 0, T24: 2, T26: 1, R3: 0, L2a: 0, L2b: 0",
 "inputs200.out": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 2, L2b: 2",
 "inputs200.py": "R: 0, T200: 3, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 1, L2b: 0",
 "β(m) < 1/√m": "R: 0, T200: 1, N: 1, L1: 0, T24: 0, T26: 4, R3: 2, L2a: 5, L2b: 1",
 "c_m ≤ β(m)": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 0, L2b: 0",
 "β(m) ≥ c_m": "R: 0, T200: 0, N: 0, L1: 0, T24: 0, T26: 0, R3: 0, L2a: 0, L2b: 0",
}
with open(EV + "below/e/result.as-returned.md", encoding="utf-8") as f:
    Etext = re.sub(r"\s+", " ", f.read())
for s, c in claims.items():
    mine = ", ".join(f"{k}: {T[k].count(s)}" for k, _ in P)
    print(f"RESULT {s!r}: mine [{mine}] ; equal to the text's: {mine == c}; the text's list stands in the text: {c in Etext}")
with open(EV + "below/sa/result.final.md", encoding="utf-8") as f:
    sa = re.sub(r"\s+", " ", f.read())
print("RESULT sa final:", {s: sa.count(s) for s in ("T200", "numbers-200", "T26", "β(m) < 1/√m", "b(18)", "β(18)", "NP°", "≤ NP°")})
# the single b(r), r <= 17, as whole numbers in T200 and R (not inside a longer run of digits)
b = [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394]
for k in ("T200", "R"):
    print("RESULT", k, "places of b(r) as a whole number, r = 10..17:", {r: len(re.findall(r"(?<![0-9])" + str(b[r - 1]) + r"(?![0-9])", T[k])) for r in range(10, 18)})
