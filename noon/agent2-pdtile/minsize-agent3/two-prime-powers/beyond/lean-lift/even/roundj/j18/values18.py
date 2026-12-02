# The footing one level down (role J18; rewritten after the reports: referee j18a's change 2): the values
# beta(2), ..., beta(17) that T18's table takes "as the brief states them".  For each r: the fraction that gives
# T18's O(r) = 2^r beta(r) - Z(r), and where it stands and IN WHICH FORM, searched in eleven texts:
#   form V: the string "beta(r) = fraction";   form C: Q3's table of its "Claim" ("= fraction" or "<= fraction");
#   form B: Q3's Theorem 6, the bound BB(r);    form N: the count "at most <2^r beta(r)> bad signings of <2^r>".
# A search for these four forms is not a reading of the statements: nothing here says that a text proves its value.
import re
from fractions import Fraction
from math import comb
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T18 = flat("round19/t18/result.final.md")
mo = re.search(r"\(O = ([\d, ]+) for r = 2, …, 17, and O\(1\) = 0\)", T18)
O = dict(zip(range(2, 18), [int(t) for t in mo.group(1).split(", ")]))
texts = {"the first text of section 17": "quarter/one/result.md", "the second text of section 17": "quarter/two/result.md", "Q3": "quarter/three/result.md",
         "N1": "nine/n1/result.final.md", "N2": "nine/n2/result.final.md", "T12": "twelve/t12/result.final.md", "T13": "twelve/t13/result.final.md",
         "T14": "fifteen/t14/result.final.md", "T15": "fifteen/t15/result.final.md", "T16": "seventeen/t16/result.final.md", "T17": "seventeen/t17/result.final.md"}
tx = {k: flat(p) for k, p in texts.items()}
BRIEF = flat("round19/brief-nineteen-COMMON.md")
named = {}
for r in range(3, 9): named[r] = "the three texts of section 17, together"
for r in range(9, 12): named[r] = "N1 and N2, together"
for r in (12, 13): named[r] = "T12 and T13, as a pair"
for r in (14, 15): named[r] = "T14 and T15, as a pair"
for r in (16, 17): named[r] = "T16 and T17, as a pair"
assert "**Twelve and thirteen** (`twelve/t12/result.final.md`, \"T12\"; `twelve/t13/result.final.md`, \"T13\"): β(12) = 539/2048, β(13) = 315/2048." in BRIEF
assert "**Fourteen and fifteen** (`fifteen/t14/result.final.md`, \"T14\"; `fifteen/t15/result.final.md`, \"T15\"): β(14) = 2023/8192, β(15) = 2327/16384." in BRIEF
assert "**Sixteen and seventeen, of this evening** (`seventeen/t16/result.final.md`, \"T16\", and `seventeen/t17/result.final.md`, \"T17\"" in BRIEF
assert "**Section 17's three texts**" in BRIEF and "β(3), …, β(8) = 1/4, 3/8, 1/4, 11/32, 7/32, 39/128" in BRIEF
assert "**Nine to eleven elements** (`nine/n1/result.final.md`, \"N1\", and `nine/n2/result.final.md`, \"N2\"" in BRIEF and "β(9) = 3/16, β(10) = 73/256, β(11) = 43/256" in BRIEF
# Q3's Claim table and Theorem 6
q3 = tx["Q3"]
mo = re.search(r"\| m \| ((?:\d+ \| )+)≥ 13 \| \|[-|]+\| \| β\(m\) \| ((?:[=≤] [\d/]+ \| )+)", q3); assert mo
ms = [int(x) for x in mo.group(1).strip(" |").split(" | ")]; vs = mo.group(2).strip(" |").split(" | ")
claim = dict(zip(ms, vs))
mo = re.search(r"BB\(3\.\.12\) = ([\d/, ]+) —", q3); assert mo
BB = dict(zip(range(3, 13), [Fraction(x) for x in mo.group(1).split(", ")]))
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
print("| r | O(r) in T18 | the value that gives it | the brief of round19 names | found as the string 'β(r) = value' in (hits) | Q3's Claim table | Q3's Theorem 6, BB(r) | found as a count 'at most … bad signings of 2^r' in |")
print("|---|---|---|---|---|---|---|---|")
for r in range(2, 18):
    bad = O[r] + Z(r); b = Fraction(bad, 2 ** r); frac = "%d/%d" % (b.numerator, b.denominator)
    if r == 2:
        print("| 2 | %d | %s | no text (T18: “β(2) = 1/2”, and of Q3's §1 “a bad signing of two elements has opposite signs”) | not searched | — | — | not searched |" % (O[r], frac)); continue
    pat = re.compile(r"β\(%d\) = %s(?![\d/])" % (r, re.escape(frac)))
    hv = ["%s (%d)" % (k, len(pat.findall(t))) for k, t in tx.items() if pat.search(t)]
    patn = re.compile(r"at most %d bad signings of %d\b" % (bad, 2 ** r))
    hn = [k for k, t in tx.items() if patn.search(t)]
    c = claim.get(r, "—")
    cform = ("“%s”: %s" % (c, "the value" if c == "= " + frac else ("a bound" if c.startswith("≤") else "another value"))) if c != "—" else "—"
    bb = BB.get(r)
    bform = ("%s: %s" % (bb, "equal to the value" if bb == b else "above the value")) if bb is not None else "—"
    print("| %d | %d | %s | %s | %s | %s | %s | %s |" % (r, O[r], frac, named[r], ", ".join(hv) or "none", cform, bform, ", ".join(hn) or "none"))
print("RESULT values18: sixteen values; four forms searched in eleven texts; no statement read by this program")
