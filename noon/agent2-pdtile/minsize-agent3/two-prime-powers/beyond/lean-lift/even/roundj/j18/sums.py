# Check (e) (role J18): every sum, product and fraction of every quoted block formed again; |E| of the four
# rows with a statement of their own from the formula; the rows' numbers against the box's; and two
# comparisons of copies (T18's table in its three copies; the places of T18 that the row texts take).
import json, re
from math import comb
from fractions import Fraction
ROOT = "/home/agent3/lean/lift-check/even/"
q = json.load(open("quotes.json"))
tok = r"(?:\d+|C\(\d+,\s*\d+\))"
expr = re.compile(r"(?<![\d/^_.,])(" + tok + r"(?:\s*[+·−]\s*" + tok + r")+)\s*=\s*\*{0,2}(\d+)(?![\d/])")
rexpr = re.compile(r"(?<![\d/^_.,])(\d+)\s*=\s*(" + tok + r"(?:\s*[+·−]\s*" + tok + r")+)(?![\d/·])")
fr = re.compile(r"(\d+)/(\d+)\s*=\s*(\d+)/(\d+)")
def val(e):
    e = re.sub(r"C\((\d+),\s*(\d+)\)", lambda m: str(comb(int(m.group(1)), int(m.group(2)))), e)
    e = e.replace("·", "*").replace("−", "-")
    assert re.fullmatch(r"[\d+*\- ]+", e), e
    return eval(e)
n = 0; bad = 0; seen = []
# chains "expression = expression (= expression …)": every member is formed and all must be equal
ex = tok + r"(?:\s*[+·−]\s*" + tok + r")*"
chain = re.compile(r"(?<![\d/^_.,])(" + ex + r"(?:\s*=\s*\*{0,2}" + ex + r")+)(?![\d/·])")
for key, v in q.items():
    b = v["block"]
    for mo in chain.finditer(b):
        members = [m.strip().strip("*") for m in mo.group(1).split("=")]
        if all(re.fullmatch(r"\d+", m) for m in members): continue      # "a = b" of two bare numbers is no sum
        vals = [val(m) for m in members]
        n += 1
        ok = (len(set(vals)) == 1)
        if not ok:
            bad += 1; print("   DIFFERENT in", key, ":", mo.group(1), "; formed again:", vals)
        seen.append((key, " = ".join(members[:-1]), int(vals[-1]) if re.fullmatch(r"\d+", members[-1]) else None, ok))
    for mo in fr.finditer(b):
        n += 1
        ok = Fraction(int(mo.group(1)), int(mo.group(2))) == Fraction(int(mo.group(3)), int(mo.group(4)))
        if not ok: bad += 1; print("   DIFFERENT fraction in", key, mo.group(0))
        seen.append((key, mo.group(0), None, ok))
print("(e) sums, products and equal fractions in the %d quoted blocks: %d formed again, %d different" % (len(q), n, bad))
for key in ("A18-end", "M", "E666-7", "R14a-R", "R10-R", "R8-R8", "R8-E864-4", "P106", "P88", "L153-end"):
    print("    %-10s %s" % (key, "; ".join("%s = %s" % (e, d) for k, e, d, ok in seen if k == key and d is not None)))
assert bad == 0
# sums that stand without "=" in two statements: the pairs of R14a's Theorem R (ii) and of R10's Theorem R
b = q["R14a-R"]["block"]
mo = re.search(r"≤ (\d+), namely (\d+) \+ (\d+) if B is one full group \(4,4,4,4,2\) at a level of 5 \(Lemma H1\), and (\d+) \+ (\d+) \+ (\d+) otherwise", b); assert mo
g = [int(x) for x in mo.groups()]
assert g[1] + g[2] == g[0] and g[3] + g[4] + g[5] == g[0]
print("    R14a-R     %d + %d = %d and %d + %d + %d = %d (the two cases of (ii), both the %d of the statement)" % (g[1], g[2], g[1] + g[2], g[3], g[4], g[5], g[3] + g[4] + g[5], g[0]))
b = q["R10-R"]["block"]
mo = re.search(r"\*\*\|S′\| \+ \|N′\(B\)\| ≤ (\d+)\*\*: at most ((?:\d+ \+ \d+, )+\d+ \+ \d+) under the five heavy structures .*? and at most (\d+ \+ \d+) otherwise", b); assert mo
pairs = [tuple(int(t) for t in x.split(" + ")) for x in mo.group(2).split(", ")] + [tuple(int(t) for t in mo.group(3).split(" + "))]
assert len(pairs) == 6 and max(a + c for a, c in pairs) == int(mo.group(1))
print("    R10-R      " + ", ".join("%d + %d = %d" % (a, c, a + c) for a, c in pairs) + "; the largest is the %s of the statement" % mo.group(1))
# |E| from the formula, and the four rows
def E(p):
    x, y, z = p
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(p), min(p) + 1, 2) if s != 0)
F0 = comb(18, 9)
def num(pat, key):
    mo = re.search(pat, q[key]["block"]); assert mo, (pat, key)
    return [int(g) for g in mo.groups()]
rows = {}
e, o, t = num(r"has at most (\d+) \+ 1248 \+ 552 = (\d+) bad signings outside F_0, that is at most (\d+) bad signings", "M"); rows[(6, 6, 6)] = ("T18, Theorem M", e, o, t)
o, t = num(r"has at most (\d+) bad signings outside F_0\(B\), that is at most (\d+) bad signings of 262144", "R14a-R"); e, = num(r"with \|T\| ≤ (\d+)", "R14a-R"); rows[(14, 2, 2)] = ("R14a, Theorem R", e, o, t)
e, o, t = num(r"has at most (\d+) \+ 1368 \+ 634 = (\d+) bad signings outside F_0, that is at most (\d+) bad signings of 262144", "R10-R"); rows[(10, 4, 4)] = ("R10, Theorem R", e, o, t)
e, o, t = num(r"has at most (\d+) \+ 1248 \+ 662 = (\d+) bad signings outside F_0, that is at most (\d+) bad signings of 262144", "R8-R8"); rows[(8, 6, 4)] = ("R8, Theorem R8", e, o, t)
print("    C(18,9) =", F0, "; 2^18 =", 2 ** 18)
# the box
brief = " ".join(open(ROOT + "roundj/brief-j-COMMON.md", encoding="utf-8").read().split())
box = brief[brief.index("> **Eighteen elements (roles T18, R14a, R10, R8).**"):brief.index("**Role J20: twenty elements.**")]
def bnum(pat):
    mo = re.search(pat, box); assert mo, pat
    return int(mo.group(1))
boxn = {(6, 6, 6): bnum(r"\(6, 6, 6\): at most (\d+)"), (14, 2, 2): bnum(r"\(14, 2, 2\): at most (\d+)"),
        (10, 4, 4): bnum(r"\(10, 4, 4\): at most (\d+)"), (8, 6, 4): bnum(r"\(8, 6, 4\): at most (\d+)")}
print("    | row | statement | the size of E in it | the size of E by the formula | outside F_0 | + 48620 | the statement's 'that is' | the box | at most 57604 |")
for p, (name, e, o, t) in rows.items():
    assert E(p) == e and o + F0 == t and t == boxn[p] and t <= 57604, (p, E(p), e, o, t, boxn[p])
    print("    | %s | %s | %d | %d | %d | %d | %d | %d | %s |" % (str(p).replace(" ", ""), name, e, E(p), o, o + F0, t, boxn[p], t <= 57604))
top = bnum(r"has at most (\d+) bad signings of 262144"); other = bnum(r"each of the 33 other first splits: at most (\d+)")
nxt = bnum(r"the next is \(12, 4, 2\) with (\d+)"); rest = bnum(r"Every multiset with another first split has at most (\d+)")
mo = re.search(r"β\(18\) = (\d+)/(\d+)", box); val18 = Fraction(int(mo.group(1)), int(mo.group(2)))
assert val18 == Fraction(top, 2 ** 18)
r18 = open("rules18.out", encoding="utf-8").read()
mo = re.search(r"the largest is \(10, 6, 2\) (\d+) that is (\d+) ; the next \(12, 4, 2\) (\d+) that is (\d+)", r18); assert mo
assert int(mo.group(2)) == other and int(mo.group(4)) == nxt
assert rest == max(t for p, (nm, e, o, t) in rows.items() if p != (6, 6, 6)) and rest >= other
print("    the box: at most %d; β(18) = %s = %d/262144; the 33 other rows at most %d (the table formed again: %s), the next %d (%s); 'another first split': %d = the largest of %s and %d" %
      (top, val18, top, other, mo.group(2), nxt, mo.group(4), rest, sorted(t for p, (nm, e, o, t) in rows.items() if p != (6, 6, 6)), other))
# copies of T18's table
def tab(path):
    L = open(ROOT + path, encoding="utf-8").read().split("\n")
    i0 = next(i for i, l in enumerate(L) if l.startswith("| 3-split | equal sums | II other | III | N′ | row | row + 48620 |"))
    out = []; i = i0 + 2
    while L[i].startswith("| ("): out.append(L[i].strip()); i += 1
    return out
tf, ts, tr = (tab("round19/t18/result." + c + ".md") for c in ("final", "as-at-second-look", "as-returned"))
print("    T18's table: %d lines in the final text; the same %d lines in the copy as at the second looks: %s; lines that differ from the copy as returned: %s" %
      (len(tf), len(ts), tf == ts, [l.split("|")[1].strip() for l, m in zip(tf, tr) if l != m] if len(tf) == len(tr) else "another number of lines"))
# the places of T18 that the three row texts take: final against as returned
fin = open(ROOT + "round19/t18/result.final.md", encoding="utf-8").read().split("\n")
ret = open(ROOT + "round19/t18/result.as-returned.md", encoding="utf-8").read().split("\n")
def line(L, start):
    c = [l for l in L if l.startswith(start)]; assert len(c) == 1, (start, len(c)); return c[0]
for name, start in (("Fact E", "**Fact E (an even number of at most twelve elements at divisors prime to 15).**"),
                    ("Lemma C18 (5)", "- (5) |N_5(B) \\ F_0(B)| ≤ 512."), ("Lemma N18 (b)", "- (b) if |N_5(B) \\ F_0(B)| > 256"),
                    ("Lemma N18 (c)", "- (c) always |N′(B)| ≤"), ("Lemma N18 (d)", "- (d) if 168 < |N_5(B) \\ F_0(B)| ≤ 256")):
    a, b = line(fin, start), line(ret, start)
    na = re.findall(r"\d+", a); nb = re.findall(r"\d+", b)
    print("    T18, %s: the line in the final text and in the text as returned: %s%s" % (name, "the same" if a == b else "DIFFERENT",
          "" if a == b else "; numbers of the returned line all among those of the final line: %s; the five numbers 544, 512, 482, 480, 484 in both: %s" %
          (set(nb) <= set(na), all(x in na and x in nb for x in ("544", "512", "482", "480", "484")))))
print("RESULT sums: no sum differs; the four rows and the box agree; copies compared")
