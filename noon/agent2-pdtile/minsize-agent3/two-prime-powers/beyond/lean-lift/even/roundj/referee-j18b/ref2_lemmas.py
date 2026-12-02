# Referee j18b, second look: the sums (a) to (d) through T18's Lemmas P106, L153 (a), P88, formed from the
# sentences of T18's proofs, cut here from T18's final text (not from the author's quotes.json).
import re
ROOT = "/home/agent3/lean/lift-check/even/"
t = " ".join(open(ROOT + "round19/t18/result.final.md", encoding="utf-8").read().split())
CL = 8984
def cut(a, b):
    i = t.index(a); j = t.index(b, i + 5); return t[i:j]
p106 = cut("**Proof of Lemma P106**", "**Proof of Lemma P88**")
p88 = cut("**Proof of Lemma P88**", "**Proof of the Rules.**")
l153 = cut("**Proof of Lemma L153**", "**Proof of Lemma P106**")
# the table's rows
def row(name):
    m = re.search(r"\| \(%s\) \| (\d+) \| (\d+) \| (\d+)(?:; (\d+) †)? \| (\d+) \| (\d+)(?:; (\d+) †)? \|" % name, t); assert m, name
    return [int(x) if x else None for x in m.groups()]
r1062 = row("10,6,2"); r153 = row("15,3"); r882 = row("8,8,2")
print("T18's table: (10,6,2)", r1062, "; (15,3)", r153, "; (8,8,2)", r882)
E1, S1, III1o, III1, N1_, _, tot1 = r1062
assert E1 + S1 + III1 + N1_ == tot1 == 8956
lim106 = (CL - E1 - S1 - N1_) // 2
assert lim106 == 990
# ---- P106: its three cases
assert "O_K = ∅: only type B, at most 40·20 = 800." in p106
assert "type A at most 2·292 = 584." in p106 and "type B at most 8·40 + 12·2 = 344. Together 928." in p106
third = re.findall(r"\(([\d,]+)\): 2·([\d·]+) \+ 20·(\d+) = (?:\d+ \+ \d+ = )?(\d+)", p106)
assert len(third) == 8, len(third)
ones = re.findall(r"\((\d,\d(?:,\d)?)\): (\d+)[;.]", p106[p106.index("with a class of one element"):])
print("P106, third case: the eight 3-splits with a product:", [(a, int(d)) for a, b, c, d in third], "; with a class of one element:", ones)
assert len(third) + len(ones) == 13
def p106_number(six=22, n622=40, oc=40, total=292):
    vals = {"O_K empty": oc * 20, "j_K <= j_C": 2 * total + 8 * oc + 12 * 2}
    for name, prod, o, tot in third:
        fs = [int(x) for x in prod.split("·")]
        parts = [int(x) for x in name.split(",")]
        # the product of the numbers of bad signings of the classes: 22 for a class of six, as written otherwise
        fs2 = [six if (f == 22 and 6 in parts) else f for f in fs]
        m = 1
        for f in fs2: m *= f
        oo = n622 if name == "6,2,2" else int(o)
        v = 2 * m + 20 * oo
        if (six, n622) == (22, 40): assert v == int(tot), (name, v, tot)
        vals[name] = v
    for name, v in ones: vals[name] = int(v)
    k = max(vals, key=lambda z: vals[z]); return vals[k], k
base = p106_number(); assert base == (976, "6,2,2") and "The largest number is 976" in p106
def rowv(l): return E1 + S1 + 2 * l + N1_
print("P106 as written: the largest of its cases is %d at (%s); the row (10,6,2) is %d + %d + 2·%d + %d = %d; closed while the lemma's number is at most %d" % (base[0], base[1], E1, S1, base[0], N1_, rowv(base[0]), lim106))
for six in (23, 24):
    v, k = p106_number(six=six); print("(a) the 22 of a class of six raised to %d (in (6,2,2) and in (6,4), the rest held): the lemma's number %d at (%s); the row %d: %s" % (six, v, k, rowv(v), "open" if rowv(v) > CL else "closed"))
assert rowv(p106_number(six=23)[0]) <= CL < rowv(p106_number(six=24)[0])
for n in (41, 42):
    v, k = p106_number(n622=n); print("(b) N1's 40 for (6,2,2) raised to %d (the rest held): the lemma's number %d at (%s); the row %d: %s" % (n, v, k, rowv(v), "open" if rowv(v) > CL else "closed"))
    v2, k2 = p106_number(n622=n, oc=n, total=292 + n - 40); print("    the same with |O_C| ≤ %d and %d bad signings of C raised with it: %d at (%s); the row %d" % (n, 292 + n - 40, v2, k2, rowv(v2)))
assert rowv(p106_number(n622=41)[0]) > CL
# the other numbers of the third case: how far each can rise alone (a list of trials, mine)
print("    trials of mine, each number of the list raised alone until the row opens:")
for name, prod, o, tot in third:
    o = int(o); x = 0
    while True:
        fs = [int(f) for f in prod.split("·")]; m = 1
        for f in fs: m *= f
        if E1 + S1 + 2 * (2 * m + 20 * (o + x + 1)) + N1_ > CL: break
        x += 1
    print("       N1's number %d for (%s) may rise by %d" % (o, name, x))
# ---- L153 (a)
assert "(a) If C has 3-split (13,1,1): b + 2o = (b + o) + o ≤ 4654 + 1236 = 5890 (T15's Theorem 1; Lemma 15s). Otherwise b + 2o ≤ 2(b + o) ≤ 2·4158 = 8316 (T15's Remark S′)." in l153
_, _, III3o, III3, N3, _, tot3 = r153
assert III3 == 8316 == 2 * 4158 and III3 + N3 == tot3 == 8860
print("L153 (a): the case (13,1,1): 4654 + 1236 = 5890; otherwise 2·4158 = 8316; the row (15,3) is 8316 + 544 = 8860; closed while the lemma's number is at most %d" % (CL - N3))
assert 2 * (4158 + 62) + 544 == CL and 2 * (4158 + 63) + 544 > CL
x = 0
while 4654 + (1236 + x + 1) + 544 <= CL: x += 1
print("(c) the case that is not (13,1,1): the 4158 may rise by 62 (2·4220 + 544 = 8984; with 63 more: %d). The case (13,1,1): the 1236 of Lemma 15s may rise by %d (4654 held), or the 4654 and the 1236 together by %d each" % (2 * 4221 + 544, x, (CL - 544 - 5890) // 2))
print("    with T15's Lemma B15's 1204 in the place of the 1202 (two more in each row of T15's second table): 2·4160 + 544 = %d, %s" % (2 * 4160 + 544, "closed" if 2 * 4160 + 544 <= CL else "open"))
assert 2 * 4160 + 544 == 8864 <= CL
# ---- P88
assert "Together at most 78·|O_C| + 8·M_C" in p88 and "(4,2,2) (|O| ≤ 8, M ≤ 24): 624 + 192 = 816" in p88 and "The largest is 816." in p88
E8, S8, III8o, III8, N8, _, tot8 = r882
assert E8 + S8 + III8 + N8 == tot8 == 8722 and III8 == 2 * 816
lim88 = (CL - E8 - S8 - N8) // 2; assert lim88 == 947
lst = {"4,2,2": 78 * 8 + 8 * 24, "5,3": 78 * 8 + 8 * 6, "6,2": 78 * 4 + 8 * 40, "6,1,1": 78 * 8, "3,3,2": 78 * 6 + 8 * 4, "4,3,1": 78 * 6, "O_C empty": 8 * 70}
for k, v in (("5,3", 672), ("6,2", 632), ("6,1,1", 624), ("3,3,2", 500), ("4,3,1", 468), ("O_C empty", 560), ("4,2,2", 816)):
    assert lst[k] == v and (str(v) in p88), (k, v)
print("P88 as written: the seven numbers of its list formed again", lst, "; the row (8,8,2) is %d + %d + 2·816 + %d = %d; closed while the lemma's number is at most %d" % (E8, S8, N8, tot8, lim88))
for o in (9, 10):
    v = 78 * o + 8 * 24; print("(d) |O| ≤ 8 at (4,2,2) raised to %d (the coefficients 78 and 8 held): %d; the row %d: %s" % (o, v, E8 + S8 + 2 * v + N8, "open" if v > lim88 else "closed"))
    c = o  # the same number as the bound for |O_K| too: the coefficients become 70 + o and o
    v2 = (70 + c) * o + c * 24; print("    the same with the coefficients raised with it (|O_K| ≤ %d): (70 + %d)·%d + %d·24 = %d: %s" % (c, c, o, c, v2, "open" if v2 > lim88 else "closed"))
assert 78 * 9 + 192 <= lim88 < 78 * 10 + 192
m = 24
while 78 * 8 + 8 * (m + 1) <= lim88: m += 1
print("    M ≤ 24 at (4,2,2) may rise to %d (78·8 + 8·%d = %d)" % (m, m, 78 * 8 + 8 * m))
print("RESULT ref2_lemmas: every assertion held")
