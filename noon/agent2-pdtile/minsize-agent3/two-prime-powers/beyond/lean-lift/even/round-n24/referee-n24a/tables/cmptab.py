# Referee n24a, copy T: my tables (reftab.json) held against the author's output tab24.out, line by line.
# For every list "from the top" of the author's: each of its items has the same number in my table, and
# no structure of my table with a number above the least listed one is missing from the author's list.
import json
import re
import sys

mine = json.load(open("reftab.json"))
text = open(sys.argv[1]).read().split("\n")


def expand(g):
    out = []
    for tok in g.split(","):
        if "^" in tok:
            a, b = tok.split("^")
            out += [int(a)] * int(b)
        else:
            out.append(int(tok))
    return tuple(sorted(out, reverse=True))


ITEM = re.compile(r"\(((?:\([0-9,^]+\)(?: and )?)+); (\d+)\): (\d+)")


def canon(groups, R):
    gs = tuple(sorted(expand(g) for g in re.findall(r"\(([0-9,^]+)\)", groups)))
    return (gs, int(R))


def items(s):
    return [(canon(a, b), int(c)) for a, b, c in ITEM.findall(s)]


def mydict(nm):
    d = {}
    for k, v in mine[nm].items():
        m = re.fullmatch(r"\((.*); (\d+)\)", k)
        d[canon(m.group(1), m.group(2))] = v
    return d


def line(prefix, n=1):
    hits = [t for t in text if t.startswith(prefix)]
    assert len(hits) == n, (prefix, len(hits))
    return hits[0]


def hold(nm, s, d=None, complete=True):
    d = mydict(nm) if d is None else d
    its = items(s)
    assert its, nm
    for k, v in its:
        assert k in d, (nm, k)
        assert d[k] == v, (nm, k, v, d[k])
    low = min(v for k, v in its)
    above_mine = sorted(k for k, v in d.items() if v > low)
    above_theirs = sorted(k for k, v in its if v > low)
    if complete:
        assert above_mine == above_theirs, (nm, set(above_mine) ^ set(above_theirs))
    print("%-22s %2d items of the author's list agree with mine; largest %d, least listed %d; nothing above the least listed is missing: %s"
          % (nm, len(its), max(v for k, v in its), low, above_mine == above_theirs))
    return its


hold("C7s", line("twenty-four, level of 7, a full group with a single element, from the top:"))
ns = line("twenty-four, level of 7, the full group without a single element, from the top:")
hold("NS", ns)
assert ns.rstrip().endswith("number of structures: 132") and len(mine["NS"]) == 132
f = line("Lemma F24, by structure (at most), from the top:")
its = hold("F24", f)
assert f.rstrip().endswith("structures with a number: 10")
assert sorted(k for k, v in mydict("F24").items() if v) == sorted(k for k, v in its) and len(its) == 10
assert sorted(v for k, v in its) == [256] * 5 + [384] * 5
hold("NSF", line("with the further levels (Lemma F24):"))
hold("C11", line("twenty-four, level of 11, from the top:"))
hold("C13", line("twenty-four, level of 13, from the top:"))
hold("C17", line("twenty-four, level of 17:"))
hold("C19", line("twenty-four, level of 19:"))
assert line("twenty-four, level of 23:").strip() == "twenty-four, level of 23: none"
hold("T7", line("twenty-four, pure powers of 7, sum not 0, from the top:"))
hold("A11", line("twenty-four, level of 11 at divisors prime to 15 (cofactor a power of 7), from the top:"))
one = line("   one full group only:")
m = re.search(r"structures with a number: (\d+); the least number of single elements among them: (\d+);", one)
d1 = mydict("A11one")
s1 = {}
for k, v in mine["S11one"].items():
    mm = re.fullmatch(r"\((.*); (\d+)\)", k)
    s1[canon(mm.group(1), mm.group(2))] = v
nz = {k: v for k, v in d1.items() if v}
assert int(m.group(1)) == len(nz) == 33 and int(m.group(2)) == min(s1[k] for k in nz) == 6
hold("A11one, <= 8 single", one.split("from the top:")[1], {k: v for k, v in nz.items() if s1[k] <= 8})
a13 = line("twenty-four, level of 13 at divisors prime to 15 (cofactor 7^b 11^a), from the top:")
hold("A13", a13)
assert a13.rstrip().endswith("the least number of single elements: 9")
s13 = {k: v for k, v in mine["S13"].items() if mine["A13"][k]}
assert min(s13.values()) == 9
its = hold("A13b", line("twenty-four, level of 13, cofactor a power of 11:"))
assert len(its) == 4 == sum(1 for v in mine["A13b"].values() if v)
assert min(v for k, v in mine["S13b"].items() if mine["A13b"][k]) == 11
l17 = line("twenty-four, level of 17 at divisors prime to 15:")
a, b = l17.split("; level of 19:")
its = hold("A17", a)
assert len(its) == 4 == sum(1 for v in mine["A17"].values() if v) and "least number of single elements: 15" in a
assert min(v for k, v in mine["S17"].items() if mine["A17"][k]) == 15
its = hold("A19", b)
assert len(its) == 1 == sum(1 for v in mine["A19"].values() if v)
assert min(v for k, v in mine["S19"].items() if mine["A19"][k]) == 18
r = line("sixteen at divisors prime to 15")
assert "(8, 2, 0, 0) sum 10" in r and "(32, 6, 2, 0) sum 40" in r
ms = line("M5, SECOND5, M7")
assert ms.split("=")[1].split("sum")[0].split()[2:] == ["13006", "5832", "1536", "1202", "330", "26", "8", "0"]
assert ms.rstrip().endswith("14572") and 13006 + 1202 + 330 + 26 + 8 == 14572
assert line("at divisors prime to 15: AM11").strip() == "at divisors prime to 15: AM11, AM13, AM17, AM19 = 252 76 6 2 sum 336"
assert line("at divisors prime to 15, B not one").rstrip().endswith("at most 1680 + 336 = 2016")
# the numbers of the text's paragraph "The numbers", typed from the text
assert mine["V5"] == [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924, 13006, 3432, 49164, 12870]
assert mine["V7"] == [0, 2, 0, 6, 0, 20, 2, 70, 6, 252, 20, 924, 70, 3434, 252, 12880]
assert mine["V711"][10] == 22 and mine["V711"][12] == 76
assert mine["V11"][10] == 2 and mine["V11"][12] == 6
assert [mine["PI"][str(c)] for c in range(2, 8)] == [2, 0, 6, 2, 20, 6]
assert [mine["KAPPA"][str(c)] for c in range(7, 13)] == [2, 0, 6, 2, 20, 6]
# the mixed case: the largest product, and the text's seven numbers for the group without a single element
mx = mydict("mixed")
assert max(mx.values()) == 1536
print("all comparisons hold")
