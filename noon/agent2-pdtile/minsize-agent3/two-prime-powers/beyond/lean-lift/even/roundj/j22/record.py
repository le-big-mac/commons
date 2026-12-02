# Check (f): the box's multiset, cut by program from the brief of this round and from the common brief of round22,
# counted over all 2^22 signings at every divisor of 93555 by cnt22.py; and the multisets with 836930 that R18a names.
import re, sys
import numpy as np
import cnt22

EVEN = "/home/agent3/lean/lift-check/even/"


def unwrap(path):
    return re.sub(r"\s+", " ", open(path, encoding="utf-8").read())


def cut_list(text, before):
    """the first bracketed list of integers after the words `before`"""
    k = text.index(before)
    mm = re.search(r"\[([0-9, ]+)\]", text[k:])
    return [int(x) for x in mm.group(1).split(",")]


jb = unwrap(EVEN + "roundj/brief-j-COMMON.md")
cb = unwrap(EVEN + "round22/brief-twenty-two-COMMON.md")
L1 = cut_list(jb, "**Twenty-two elements (roles T22")
L2 = cut_list(cb, "the eleven pairs on Z_93555")
assert L1 == L2 and len(L1) == 11, (L1, L2)
print("the eleven values, cut from the brief of this round and from the common brief of round22 (equal):", L1)
n = 93555
assert n == 3 ** 5 * 5 * 7 * 11
B = sorted(L1 + L1)


def report(name, B, n, expect=None, verbose=False):
    fs = cnt22.first_split(B, n)
    r = cnt22.count(B, n, verbose=verbose)
    print("%s: n = %d, %d elements, %d different values, first split %s at level %s of 3" % (name, n, len(B), len(set(B)), fs[0], fs[1]))
    print("   bad signings %d of %d; of sum 0: %d (every one bad: %s); outside sum 0: %d; outside sum 0 and bad at a divisor prime to 3: %d"
          % (r["bad"], 1 << len(B), r["sum0"], r["sum0_all_bad"], r["outside"], r["nprime"]))
    print("   divisors: %d; divisors at which some signing is bad: %s" % (len(r["per"]), [d for d, c in r["per"].items() if c]))
    if expect is not None:
        assert r["bad"] == expect, (r["bad"], expect)
        print("   ASSERTED: bad signings = %d" % expect)
    sys.stdout.flush()
    return r


r = report("the box's multiset (eleven pairs)", B, n, expect=836930, verbose=True)
assert r["sum0"] == 705432 and r["outside"] == 131498 and r["sum0_all_bad"]
assert (r["bad"], 1 << 22) == (836930, 4194304)
from fractions import Fraction
print("   share:", Fraction(r["bad"], 1 << 22), "= 836930/4194304; 836930 - 705432 =", 836930 - 705432)
assert Fraction(r["bad"], 1 << 22) == Fraction(418465, 2097152)

# the record reduced modulo 8505 (R18a's Remark R22''' (3): 836928 occurs on Z_8505)
B2 = sorted(b % 8505 for b in B)
report("the same reduced modulo 8505", B2, 8505, expect=836928)

# R18a's Remark R22''' (1): the multiset with twenty different values, cut from R18a's final text
ra = unwrap(EVEN + "round22/r18a/result.final.md")
L3 = cut_list(ra, "836930 is attained by a multiset that is not eleven pairs")
assert len(L3) == 22
report("R18a, Remark R22''' (1) (cut from its final text)", L3, n, expect=836930)

# its (2) (iii): the same with P = {31348, 48358} and P' = {18713, 1703}
k = ra.index("the multiset of (1) with P = {")
mm = re.search(r"P = \{(\d+), (\d+)\} and P′ = \{(\d+), (\d+)\}", ra[k:k + 200])
P = [int(x) for x in mm.groups()]
L4 = [x for x in L3 if x not in (31348, 18713)] + P
assert len(L4) == 22 and len(set(L4)) == 22, L4
report("R18a, Remark R22''' (2) (iii) (twenty-two different values)", L4, n, expect=836930)
print("record.py: done, every assertion held")
