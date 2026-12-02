# Third look: Remark E6 (c), (d), its limit; Remark E7.
import re, math, glob, os
E = "/home/agent3/lean/lift-check/even/"
flat = lambda p: re.sub(r"\s+", " ", open(p, encoding="utf-8").read())
# (c) by the Rules as T24's Statement 1 words them: which rule holds O(r) of which class
splits = [(24,)] + [(a, 24 - a) for a in range(12, 24)] + [(a, b, 24 - a - b) for a in range(8, 23) for b in range(1, a + 1) if 1 <= 24 - a - b <= b]
assert len(splits) == 61
T = flat(E + "round24e/t24/result.final.md")
openrows = [(20,2,2),(16,6,2),(14,8,2),(12,10,2),(16,4,4),(14,6,4),(12,8,4),(10,10,4),(12,6,6),(10,8,6),(8,8,8)]
takes = {18: [], 20: [], 22: []}
for s in splits:
    ev = [r for r in s if r % 2 == 0]; od = [r for r in s if r % 2 == 1]
    if len(s) == 1 or s == (23, 1):
        Oterms = []                                  # (R1): II = III = empty
    elif len(od) == 0:
        Oterms = list(s)                             # (R2): prod (Z(r_t) + O(r_t)) - prod Z(r_t); (R4) has NP of unions and M only
    elif len(s) == 2:
        Oterms = list(s)                             # (R3): O(a), O(c), os(a), os(c), a and c odd
    elif 1 in s:
        Oterms = []                                  # (R5): NU(a+1), NU(c+1) only
    else:
        Oterms = list(s)                             # (R6): O(x), O(y), O(z) and PP(y, z)
    for r in (18, 20, 22):
        if r in Oterms:
            takes[r].append(s)
for r in takes:
    print("O(%d) = b(%d) - Z(%d) stands as a term in the rule of: closed %s; open %s" % (r, r, r, [s for s in takes[r] if s not in openrows], [s for s in takes[r] if s in openrows]))
assert sorted(s for s in takes[18] if s not in openrows) == sorted([(18, 6), (18, 4, 2), (18, 3, 3)]) and [s for s in takes[20] if s not in openrows] == [(20, 4)] and [s for s in takes[22] if s not in openrows] == [(22, 2)]
print("rows with a class of 18, 20 or 22 whose rule has no O of it ((R5)):", [s for s in splits if any(r in s for r in (18, 20, 22)) and not any(s in takes[r] for r in takes)])
# the limit
Z18 = math.comb(18, 9)
assert Z18 + 9278 == 57898 and 57898 <= 86337 and 62838 + 2 * 57604 == 178046 and 62838 + 2 * 86337 < 235513
print("the limit: b(18) with T18's 9278: 48620 + 9278 = 57898 <= 86337; O21's row (18,3) would read 62838 + 2*57898 =", 62838 + 2 * 57898, "; the sentence with 86337 stands in T24:", "(21,3) stays closed only while b(19) ≤ 86337 and b(18) ≤ 86337" in T)
print("T24's Remark B, its 'Given' for the fuller form:", T[T.index("for the fuller form:"):T.index("for the fuller form:") + 170])
# (d) stems
stems = ["β(18)", "β(20)", "β(22)", "b(18)", "b(20)", "b(22)", "57604", "219190", "836930", "14401/65536", "109595/524288", "418465/2097152"]
files = {k: E + "round24e/%s/result.final.md" % k.lower() for k in ("R1644", "R1464", "R1284", "R10104", "R1266", "R1086", "R888", "P24")}
files.update({"R20h": E + "round24d/r20h/result.final.md", "R20a": E + "round24d/r20a/result.final.md", "Z20b": E + "round24d/z20b/result.final.md",
              "Z20": E + "round24b/z20/result.final.md", "U22": E + "round24b/u22/result.final.md", "H24": E + "round24b/h24/result.final.md",
              "N24": E + "round-n24/n24/result.final.md", "N22": E + "round23/n22/result.final.md"})
for k, p in files.items():
    t = flat(p)
    h = {s: t.count(s) for s in stems if t.count(s)}
    print("  %s: %s" % (k, h if h else "no stem"))
    if k in ("N24", "N22"):
        for s in h:
            for m in list(re.finditer(re.escape(s), t))[:3]:
                print("        %s: ...%s..." % (s, t[max(0, m.start() - 110):m.start() + 90]))
# what the three numbers of piece (a) are given, at their sources
for name, p, pat in (("T22", E + "round22/t22/result.final.md", "Corollary B22"), ("T22", E + "round22/t22/result.final.md", "β(18), β(20)")):
    t = flat(p)
    ms = list(re.finditer(re.escape(pat), t))
    print("%s: %d hits of %r" % (name, len(ms), pat))
    for m in ms[:3]:
        print("        ...%s..." % t[max(0, m.start() - 200):m.start() + 420])
# E7
A = flat(E + "round24d/r20a/result.final.md")
print("E7: R20a has 'if 25 ∤ n, at most **501674**':", "if 25 ∤ n, at most **501674**" in A, "; 'the cruder 32626 gives 501718':", "the cruder 32626 gives 501718" in A, "; in Theorem R24 (iii) '335920 + 4·32626 + 4366 + 30928 = 501718':", "335920 + 4·32626 + 4366 + 30928 = 501718" in A)
assert 335920 + 4 * 32626 + 4366 + 30928 == 501718 and 501674 < 501718 < 501868 < 501944 and max(501944, 501826, 501718, 499906) == 501944 and max(501826, 501718, 499906) < 501868
print("E7: 501674 < 501718 < 501868 < 501944; the 3206100 and E2 come out with 501718 in the place of 501674: ASSERTED")
