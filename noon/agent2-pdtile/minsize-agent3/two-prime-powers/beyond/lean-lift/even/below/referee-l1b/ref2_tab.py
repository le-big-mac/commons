# Second look: the two tables of the revised text against my numbers; the look-up of the text's numbers again.
import re, json, os
from fractions import Fraction as Fr
from math import comb, isqrt
from refcore import M
L = '/home/agent3/lean/lift-check/even/below/l1/'
B = '/home/agent3/lean/lift-check/even/below/'
P = 10 ** 40
def sqrt_up(x): return Fr(isqrt((x.numerator * P * P) // x.denominator) + 1, P)
def cut(x, places):
    v = (x.numerator * 10 ** places) // x.denominator
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
def up(x, places):
    v = -((-x.numerator * 10 ** places) // x.denominator)
    return f"{v // 10**places}.{v % 10**places:0{places}d}"
U = {}
for line in open('u-own-10001.tsv'):
    a = line.split('\t'); U[int(a[0])] = int(a[1])
J = json.load(open('list-100.json'))
w = [0] * 102
for k, c in J['tally'].items():
    kk, need = (int(x) for x in k.split(','))
    if kk <= 100: w[kk] += c
def C_up(r0): return sum(Fr(w[k], 2 ** (k - 1)) * r0 * (sqrt_up(Fr(r0 + 1, r0 + 3 - 2 * k)) - 1) for k in range(4, 101) if w[k]) + Fr(4, 10 ** 6)
C0 = Fr(190110, 10 ** 6)
Wup = Fr(19010911599666602645, 10 ** 20)
full = open(L + 'result.as-at-second-look.md').read()
txt = full.split('\n')
i = [j for j, l in enumerate(txt) if l.startswith('  | r0 | 201')]
assert len(i) == 1
r0s = [int(x) for x in txt[i[0]].split('|')[2:-1]]
cs = [x.strip() for x in txt[i[0] + 2].split('|')[2:-1]]
bad = [r0 for r0, c in zip(r0s, cs) if up(C_up(r0), 7) != c]
print(f"table of C(r0) in the revised text: {len(r0s)} sizes; different from mine (weights of my listing, rounded up at the 7th place): {bad if bad else 'none'}")
i = [j for j, l in enumerate(txt) if l.startswith('| r | U(r)/M(r) (cut off)')]
assert len(i) == 1
print("header of table (g):", txt[i[0]])
n = 0; badcells = []
for l in txt[i[0] + 2:]:
    if not l.startswith('|'): break
    a = [x.strip() for x in l.split('|')[1:-1]]
    r = int(a[0]); sh = Fr(U[r], M(r)); n += 1
    mine = [cut(sh, 9), up(Wup + C_up(r) / r, 9),
            up(Fr(1901091160, 10 ** 10) + Fr(79342, 10 ** 5) / r + Fr(659, 100) / (r * r), 9),
            up(C0 + Fr(822, 1000) / r, 9), up(C0 + Fr(85, 100) / r, 9),
            cut(Fr(1901091159, 10 ** 10) + Fr(79341, 10 ** 5) / (r + 2), 9)]
    for j in range(6):
        if mine[j] != a[j + 1]: badcells.append((r, j, a[j + 1], mine[j]))
print(f"table (g): {n} rows, {6 * n} cells (share cut off, four upper bounds rounded up, lower bound cut off): different from mine {badcells if badcells else 'none'}")

# the look-up again, by the author's rule, over the frozen text; the haystack without referee l1b's report (which I may not open)
cutp = full.find("## 9. Files")
body = full[:cutp]
toks = sorted(set(re.findall(r"\d+\.\d{3,}|\d{5,}", body)), key=lambda x: (len(x), x))
hay_a = ""
for f in sorted(os.listdir(L)):
    if f.endswith(".out") and not f.startswith("numchk"):
        hay_a += open(L + f).read() + "\n"
R = open(B + "r/result.final.md").read()
hay_a += [l for l in R.split("\n") if l.startswith("U(m) for m = 5, 7")][0]
hay_a += open(B + "plan-tail/ulimit.out").read()
hay_b = hay_a + open(B + "report-referee-l1a.md").read()
miss_b = [t for t in toks if t not in hay_b]
miss_a = [t for t in toks if t not in hay_a]
print(f"look-up by the author's rule over the frozen text: {len(toks)} numbers; not found in the author's outputs, R's line, ulimit.out and l1a's report: {len(miss_b)}")
print("   ", miss_b)
print(f"    not found without l1a's report either: {len(miss_a)}; the ones that only l1a's report has: {[t for t in miss_a if t not in miss_b]}")
mine_hay = ""
for f in sorted(os.listdir('.')):
    if f.endswith(".out") and not f.startswith(("bounds2", "ctx", "tab2")):
        mine_hay += open(f).read() + "\n"
seventeen = ['1.467', '54449', '0.2286', '0.8235', '0.8322', '0.8540', '0.8793', '0.9379', '1.0382', '1.8569', '2.3284', '890001', '0.00002', '0.000000884', '0.190188500', '0.190318203', '0.190109115996666026443364']
extra = [t for t in miss_b if t not in seventeen]
print(f"    of these, beyond the text's seventeen: {extra}; each of them in an output of my own first look: {[t in mine_hay for t in extra]}")
print(f"    the text's seventeen all among the not found: {all(t in miss_b for t in seventeen)}")
