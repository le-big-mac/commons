# one-off: more additions to the programs after the referees' reports (run once)
p = 'eq20.py'
s = open(p, encoding='utf-8').read()
s += '''

# ------------------------------------------------------------------ added after the referees' reports
# (referee j20b's line on the modulus) the split levels of the two classes of six of the class of sixteen
print()
print("added after the reports: the levels of 3 of the two multisets with 219190")
for r in c[:2]:
    B, n = r["list"], r["n"]
    split, j0, parts = cnt20.first_split(B, n)
    Cel = [B[t] for t in parts[0]]
    spC, jC, partsC = cnt20.first_split(Cel, n)
    six = [[Cel[t] for t in pc] for pc in partsC if len(pc) == 6]
    lev = []
    for K in six:
        spK, jK, _ = cnt20.first_split(K, n)
        lev.append((spK, jK))
    four = [[Cel[t] for t in pc] for pc in partsC if len(pc) == 4][0]
    spF, jF, _ = cnt20.first_split(four, n)
    levels = sorted({j0, jC} | {j for _, j in lev if j is not None})
    v3n = 0
    while n % 3 ** (v3n + 1) == 0:
        v3n += 1
    print("   %s: first split at level %d; the sixteen part as %s at level %d; the two classes of six part as %s at level %s and "
          "as %s at level %s; the class of four: %s; levels of 3 that carry a split: %s; 3^%d divides the modulus %d = 3^%d * %d"
          % (r["label"][:22], j0, spC, jC, lev[0][0], lev[0][1], lev[1][0], lev[1][1], spF, levels, max(levels), n, v3n, n // 3 ** v3n))
    assert lev[0][1] is not None and lev[1][1] is not None and lev[0][1] != lev[1][1] and len(levels) == 4
print("ASSERTED on both: the two classes of six both part, at different levels, and four levels of 3 carry a split; "
      "81 * 5 * 7 = %d" % (81 * 5 * 7))
'''
open(p, 'w', encoding='utf-8').write(s)

p = 'names20.py'
s = open(p, encoding='utf-8').read()
s += '''
print()
print("(5) added after the reports: stems in the seven final texts (line breaks taken out)")
for stem in ["wording", "219160", "34404", "Remark S1", "34406", "219142", "219154", "2835 divides", "divides its modulus", "divides the modulus"]:
    print("     %-22s " % stem + "  ".join("%s: %d" % (NAME[r], flat[r].count(stem)) for r in ROLES))
'''
open(p, 'w', encoding='utf-8').write(s)

p = 'given20.py'
s = open(p, encoding='utf-8').read()
s += '''
# ------------------------------------------------------------------ added after the referees' reports
# (referee j20b's argument) the two statements from which the row (16,2,2) closes by one sum: do they stand in the
# copies AS RETURNED of the two texts, and in the copies as at the second looks?
print()
print("added after the reports: the two statements of referee j20b's argument, in the three copies of their texts")
def raw(pth):
    return " ".join(open(pth, encoding="utf-8").read().split())
S = [("R16a", "r16a", "**Theorem R20 (the row (16,2,2)).** *Given: Proposition 1, Lemmas I20, W20, H20, N20h; for \\"attained\\" the count of part 3.* Let B be a multiset of twenty elements on an odd modulus whose 3-split is (16,2,2). Then Bad(B) \\\\ F_0(B) ⊂ T ∪ S ∪ W ∪ N′(B) with |T| = 22880, |S| ≤ 544, |W| ≤ 4·(2208 + s_C), s_C ≤ 18, and:"),
     ("R16a", "r16a", "- (i) **always: at most 22880 + 8832 + 4·s_C + |S| + |N′(B)| ≤ 32328 + |N′(B)| bad signings outside F_0(B)**;"),
     ("R16a", "r16a", "- (ii) **if B is one full group (4,4,4,4,4) at a level of 5: at most 34434 outside F_0(B), that is at most 219190 bad signings of 1048576, and this is attained** (the brief's multiset: 22880 + 8832 + 544 + 2178);"),
     ("R16a", "r16a", "A multiset is *one full group s at level i of 5* if it lies in one class modulo 5^(i−1) and its classes modulo 5^i have the five sizes s."),
     ("T20", "t20", "For every multiset B of twenty elements **|N′(B)| ≤ 2178 = 2050 + 128**"),
     ("T20", "t20", "- So |N′(B)| > 2076 only if B is one full group (4,4,4,4,4) at a level of 5;")]
for name, r, sent in S:
    row = []
    for cp in ["result.final.md", "result.as-at-second-look.md", "result.as-returned.md"]:
        row.append(raw(EV + "round20/%s/%s" % (r, cp)).count(sent))
    print("   %-5s final / second looks / as returned: %d / %d / %d   | %s" % (name, row[0], row[1], row[2], sent[:100] + (" …" if len(sent) > 100 else "")))
    assert row[0] == 1 and row[2] == 1, (name, sent[:40], row)
print("ASSERTED: each of the six stands once in the final text and once in the copy as returned of its text")
'''
open(p, 'w', encoding='utf-8').write(s)
print("ok")
