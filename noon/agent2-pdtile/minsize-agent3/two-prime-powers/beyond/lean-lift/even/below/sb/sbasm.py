# Assembles result.md from result.src.md and the outputs (so that no table or count is typed by hand).
import re
src = open('result.src.md').read()
num = open('sbnum-100.out').read().split('\n')
rows = {}
for ln in num:
    f = [x.strip() for x in ln.split('|')]
    if len(f) == 10 and f[0].isdigit():
        rows[int(f[0])] = f
tab = ["| m | τ(m), unit 2^m | τ(m)/c_m | τ*(m), unit 2^m | τ*(m)/c_m, unit C(m, m/2) | even number 2·⌊τ*·2^(m−1)⌋ | τ* ≤ 0.0034766 | τ*/c_m ≤ 0.035 | count from below (26 to 40 given in the brief; 60 from the search report) | quotient |",
       "|---|---|---|---|---|---|---|---|---|---|"]
for m in range(26, 101, 2):
    f = rows[m]
    tab.append("| " + " | ".join([f[0], f[1], f[2], f[3], f[4], f[5], "yes" if f[6] == "True" else "no", "yes" if f[7] == "True" else "no", f[8], f[9]]) + " |")
for m in range(34, 101, 2):
    assert rows[m][6] == "True", m
assert rows[32][6] == "False"
for m in range(24, 101, 2):
    assert rows[m][7] == "True", m
q = [float(rows[m][9]) for m in range(10, 25, 2)]
r1024 = "%.3f to %.3f" % (min(q), max(q))
i40 = num.index("m = 40"); i60 = num.index("m = 60")
p40 = "\n".join(x[:150] for x in num[i40:i60])
t8 = open('sbtest-8.out').read().rstrip()
t7l = open('sbtest-7.out').read().split('\n')
t7 = " ".join(x.strip() for x in t7l[1:4]) + "."
def pairs(fn):
    tot = sig = 0
    on = False
    for ln in open(fn).read().split('\n'):
        if ln.startswith("by pattern"):
            on = True; continue
        if ln.startswith("pattern 5:"):
            on = False
        if on and ln.strip():
            f = ln.split()
            tot += int(f[1]); sig += int(f[2])
    return tot, sig
def five(fn):
    s = open(fn).read()
    a = int(re.search(r"'k>=2 cases': (\d+)", s).group(1)); b = int(re.search(r"'k>=2 with signing': (\d+)", s).group(1))
    return a, b
def mult(fn):
    s = open(fn).read()
    return int(re.search(r"multisets: (\d+), with N' not empty: (\d+)", s).group(1)), int(re.search(r"with N' not empty: (\d+)", s).group(1))
p8 = pairs('sbtest-8.out'); p7 = pairs('sbtest-7.out')
k2 = [five(f) for f in ('sbtest-trial.out', 'sbtest-7.out', 'sbtest-8.out')]
m7 = mult('sbtest-7.out'); m8 = mult('sbtest-8.out')
p0 = ["   | m | " + " | ".join(str(m) for m in (26, 28, 32, 34, 40, 56, 60, 100)) + " |", "   |" + "---|" * 9,
      "   | τ*(m), unit 2^m | " + " | ".join(rows[m][3] for m in (26, 28, 32, 34, 40, 56, 60, 100)) + " |",
      "   | τ*(m)/c_m, unit C(m, m/2) | " + " | ".join(rows[m][4] for m in (26, 28, 32, 34, 40, 56, 60, 100)) + " |",
      "   | τ(m), unit 2^m | " + " | ".join(rows[m][1] for m in (26, 28, 32, 34, 40, 56, 60, 100)) + " |"]
def flat(fn):
    return " ".join(open(fn).read().split("\n"))
def grab(fn, quote):
    assert quote in flat(fn), (fn, quote)
    return quote
def verdict(fn, quote):
    t = flat(fn)
    assert quote in t[t.index("## Report (the referee)"):], (fn, quote)
    return quote
ux = open('sbunix.out').read()
def nu(M0):
    mm = re.search(r"nu\(%d\): ([0-9.]+) < nu < ([0-9.]+)" % M0, ux)
    return mm.group(1), mm.group(2)
E = "/home/agent3/lean/lift-check/even/"
loss = {int(mm.group(1)): (mm.group(2), mm.group(3)) for mm in re.finditer(r"3\. m = (\d+): tau\* without Lemma 3 \(d\) is larger by ([0-9.]+); of this the pattern \{5,7\} has ([0-9.]+)", open('sblast.out').read())}
rep = {
 "@@NU100S@@": nu(100)[0][:15], "@@NU100@@": "%s < ν(100) < %s" % nu(100), "@@NU400@@": "%s < ν(400) < %s" % nu(400), "@@NU2000@@": "%s < ν(2000) < %s" % nu(2000),
 "@@VSBA@@": verdict("../report-referee-sba.md", "In my part the text stands: I found no step that fails, no configuration that a maximum leaves out, and no number that my own programs do not reproduce."),
 "@@VSBB@@": verdict("../report-referee-sbb.md", "The text stands in my part, as given: every number of Theorem 5 that I recomputed from the words of Lemmas 2, 3, 4 and Theorem 5 came out the same, and no count exceeded a bound."),
 "@@QJR@@": grab(E + "below/j/result.final.md", "rests on that text's Lemma 1 and its statement (1)"),
 "@@QJ3@@": grab(E + "below/j/result.final.md", "N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even"),
 "@@QJ5@@": grab(E + "below/j/result.final.md", "c_h < √(2/(π(h + 1/2))) for every h ≥ 1"),
 "@@QKR@@": grab(E + "kconst/one/result.md", "Let p ∈ A(O), g′ = g/p"),
 "@@QSUMS3@@": grab(E + "kconst/one/result.md", "`sums3.py` lists the 16,581 patterns with N ≤ 33 one by one, with the weights of each shape, and bounds those with 35 ≤ N ≤ 61 by the first text's weights (2.4·10^(−6) in all)"),
 "@@QLW@@": grab(E + "root/one/result.md", "A(N − 1) ≤ 2^(N−1)·(u + 1)·x^u, u = (N − 1)/2, x < 0.5783 (proof of Lemma W there)"),
 "@@QP2@@": grab(E + "kpairs/p2/result.final.md", "h_6(2) = 1/2048, h_6(4) = 4097/8388608, h_6(6) < 3.33·10⁻⁴, h_6(8) < 2.23·10⁻⁴, and for m ≥ 10: h_6(m) ≤ (c*_m)^5 ≤ (c*_10)^5 = (210/1024)^5 < 3.63·10⁻⁴; so H_6 = h_6(4)"),
 "@@CHK_SBA_F@@": verdict("../report-referee-sba-2.md", "**Remark (f).** The argument is right."),
 "@@V2SBA@@": verdict("../report-referee-sba-2.md", "The revision stands: no statement's value is touched, my four changes are made, and every number I formed again came out as the text has it."),
 "@@V2SBB@@": verdict("../report-referee-sbb-2.md", "The numbers stand: every stated digit of ν(100), ν(400), ν(2000), the count of patterns without 3 and Remark (e) came out the same by my own exact programs."),
 "@@LOSS34@@": loss[34][0], "@@LOSS34P@@": loss[34][1], "@@LOSS40@@": loss[40][0], "@@LOSS40P@@": loss[40][1], "@@R24@@": rows[24][4],
 "@@LAST@@": "\n".join(x[:260] for x in open('sblast.out').read().rstrip().split("\n")),
 "@@UNIX@@": ux.rstrip(), "@@F2X@@": open('sbf2x.out').read().rstrip(), "@@WITHOUT@@": open('sbwithout.out').read().rstrip(), "@@COMB@@": open('sbcomb.out').read().rstrip(),
 "@@P0TABLE@@": "\n".join(p0), "@@TS26@@": rows[26][3], "@@TS32@@": rows[32][3], "@@TS34@@": rows[34][3], "@@TS40@@": rows[40][3],
 "@@EV26@@": rows[26][5], "@@EV40@@": rows[40][5], "@@Q26@@": rows[26][9], "@@Q40@@": rows[40][9], "@@Q60@@": rows[60][9],
 "@@TABLE@@": "\n".join(tab), "@@P40@@": p40, "@@UNI@@": open('sbuni-2000.out').read().rstrip(), "@@LEAD@@": open('sblead.out').read().rstrip(),
 "@@TWO@@": "\n".join(x[:215] for x in open('sbtwo.out').read().split("\n") if x[:8] in ("m =  10:", "m =  26:", "m =  38:", "m =  40:", "m =  48:", "m =  56:")), "@@MORE@@": open('sbmore.out').read().rstrip(), "@@T8@@": t8, "@@T7@@": t7, "@@CHK@@": open('sbchk.out').read().rstrip(), "@@R1024@@": r1024,
 "@@PAIRS8@@": "{:,}".format(p8[0]), "@@PAIRS8SIG@@": "{:,}".format(p8[1]), "@@PAIRS7@@": "{:,}".format(p7[0]),
 "@@K2PAIRS@@": str(sum(a for a, b in k2)), "@@K2SIG@@": str(sum(b for a, b in k2)),
 "@@TOTALM@@": "{:,}".format(m7[0] + m8[0]), "@@TOTALN@@": "{:,}".format(m7[1] + m8[1]),
}
for k, v in rep.items():
    assert k in src or k == "@@CHK_SBA_F@@", k
    src = src.replace(k, v)
assert "@@" not in src, re.findall(r"@@\w+@@", src)
open('result.md', 'w').write(src)
print("written result.md:", len(src), "characters;", rep["@@R1024@@"], rep["@@PAIRS8@@"], rep["@@PAIRS8SIG@@"], rep["@@PAIRS7@@"], rep["@@K2PAIRS@@"], rep["@@K2SIG@@"], rep["@@TOTALM@@"], rep["@@TOTALN@@"])
