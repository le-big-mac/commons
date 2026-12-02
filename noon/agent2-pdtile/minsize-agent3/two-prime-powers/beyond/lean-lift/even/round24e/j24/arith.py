# arith.py -- check (e): the sums of the row statements as the final texts have them, formed again;
# |E| of each open row by the formula; the table of the twelve numbers against 501954;
# and the four lists of R20h's Statement 11 without N24's two propositions (my arithmetic).
import json
import re
from math import comb

EVEN = "/home/agent3/lean/lift-check/even/"
Q = json.load(open("quotes.json", encoding="utf-8"))
TARGET = 3206110 - comb(24, 12)
assert comb(24, 12) == 2704156 and TARGET == 501954 and 2 ** 24 == 16777216


def flat(p):
    return re.sub(r"\s+", " ", open(EVEN + p, encoding="utf-8").read())


def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
               for s in range(-min(x, y, z), min(x, y, z) + 1, 2) if s != 0)


def sums_in(text):
    """every 'a + b + c (+ d) = e' of plain integers in a quotation, formed again"""
    res = []
    term = r"\d+(?:·\d+)?"

    def val(t):
        v = 1
        for f in t.split("·"):
            v *= int(f)
        return v
    for m in re.finditer(r"((?:" + term + r" \+ )+" + term + r") = \**(\d+)\**", text):
        parts = m.group(1).split(" + ")
        res.append((parts, int(m.group(2)), sum(val(t) for t in parts) == int(m.group(2))))
    for m in re.finditer(r"(\d+) = ((?:" + term + r" \+ )+" + term + r")", text):   # the total first
        parts = m.group(2).split(" + ")
        res.append((parts, int(m.group(1)), sum(val(t) for t in parts) == int(m.group(1))))
    return res


out = []
allok = True
print("sums of the quoted statements, formed again:")
for key in ("R1644.i", "R1644.iii", "R1644.iv", "R1464.stmt", "R1464.form", "R1284.stmt", "R10104.stmt", "R1266.stmt",
            "R1086.stmt", "R888.stmt", "P24.stmt", "R20h.stmt", "R20a.vi"):
    for parts, said, ok in sums_in(Q[key]):
        allok &= ok
        print(f"  {key}: {' + '.join(parts)}; the text: {said}; {'equal' if ok else 'DIFFERS'}")
# the row of the table of R1464's forms: III, S', N' and the row; E from the statement
m = re.search(r"\| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", Q["R1464.form"])
iii, s, npr, row, room = map(int, m.groups())
e1464 = int(re.search(r"\|E\| = (\d+)", Q["R1464.stmt"]).group(1))
ok = e1464 + iii + s + npr == row and TARGET - row == room
allok &= ok
print(f"  R1464.form: {e1464} + {iii} + {s} + {npr} = {e1464 + iii + s + npr}; the table: {row}, {room} below; {'equal' if ok else 'DIFFERS'}")

# ---------- |E| by the formula ----------
print("|E| (three equal class sums other than 0) by the formula, against the first summand of each text:")
rows = [
    ((20, 2, 2), "R20h", r"\(R20a.s Theorem R24 \(vi\): \"the brief.s multiset on Z_467775: 501954 = (\d+) \+", "R20h.stmt", r"at most (\d+) bad signings outside \"sum 0\""),
    ((16, 6, 2), "P24", r"- (\d+) \+ 10880", "P24.stmt", r"= \*\*(495776)\*\*"),
    ((14, 8, 2), "P24", r"- (\d+) \+ 16520", "P24.stmt", r"= \*\*(488432)\*\*"),
    ((12, 10, 2), "P24", r"- (\d+) \+ 16096", "P24.stmt", r"= \*\*(493296)\*\*"),
    ((16, 4, 4), "R1644", r"at most (\d+) \+ 13068", "R1644.i", None),
    ((14, 6, 4), "R1464", r"\|E\| = (\d+)", "R1464.stmt", r"= (\d+) bad signings outside F_0"),
    ((12, 8, 4), "R1284", r"\|E\| = (\d+) exactly", "R1284.stmt", r"= (\d+) bad signings outside F_0"),
    ((10, 10, 4), "R10104", r"\|E\| = (\d+) exactly", "R10104.stmt", r"= (\d+) bad signings outside F_0"),
    ((12, 6, 6), "R1266", r"\|E\| = (\d+), and", "R1266.stmt", r"= (\d+) bad signings outside F_0"),
    ((10, 8, 6), "R1086", r"\|E\| = (\d+), and", "R1086.stmt", r"= (\d+) bad signings outside F_0"),
    ((8, 8, 8), "R888", r"\|E\| = (\d+),", "R888.stmt", r"= (\d+) bad signings outside F_0"),
]
number = {}
for split, text, pe, key, pn in rows:
    said_e = int(re.search(pe, Q[key]).group(1))
    ok = said_e == E(*split)
    allok &= ok
    if pn is None:   # R1644: the number of (iv)
        n = int(re.search(r"every multiset of the row has at most (\d+) bad signings outside F_0", Q["R1644.iv"]).group(1))
    else:
        n = int(re.search(pn, Q[key]).group(1))
    number[split] = (text, n)
    print(f"  {split}: formula {E(*split)}; {text}: {said_e}; {'equal' if ok else 'DIFFERS'}")

# ---------- the table of the twelve numbers ----------
so = open("splits61.out", encoding="utf-8").read()
m = re.search(r"the largest closed row: \((\d+), (\d+), (\d+)\) with (\d+), (\d+) below (\d+)", so)
lc_split = tuple(int(m.group(i)) for i in (1, 2, 3))
lc = int(m.group(4))
assert int(m.group(6)) == TARGET
lines = ["| rows | text and statement | at most, outside \"sum 0\" | below 501954 | at most, in all |", "|---|---|---|---|---|"]
lines.append(f"| the fifty closed rows (the largest: {lc_split}) | T24, Theorem A24 | {lc} | {TARGET - lc} | {lc + comb(24, 12)} |")
names = {"R20h": "R20h, Statement 12", "P24": "P24, Theorem 6", "R1644": "R1644, Theorem R1644 (iv)", "R1464": "R1464, Theorem R1464",
         "R1284": "R1284, Theorem R1284", "R10104": "R10104, Theorem R10104 (a)", "R1266": "R1266, Theorem R1266 (i)",
         "R1086": "R1086, Theorem R1086 (i)", "R888": "R888, Theorem R888"}
for split, (text, n) in number.items():
    assert n <= TARGET
    lines.append(f"| {split} | {names[text]} | {n} | {TARGET - n} | {n + comb(24, 12)} |")
open("table_e.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("the twelve numbers (written to table_e.md):")
print("\n".join(lines))
big = max(n for _, n in number.values())
print(f"the largest of the twelve: {max(big, lc)}; rows that reach {TARGET}: {[s for s, (_, n) in number.items() if n == TARGET]}; "
      f"the largest of the eleven others: {max([lc] + [n for s, (_, n) in number.items() if n != TARGET])}")

# ---------- R20h's Statement 11: the four lists without N24's two propositions ----------
r20h = flat("round24d/r20h/result.final.md")
n24 = flat("round-n24/n24/result.final.md")
wo = [int(v) for v in re.search(r"Without the two propositions \(b\) has (\d+), (\d+), (\d+), (\d+) for the four lists with a class of twelve or more", Q["N24.given"]).groups()]
# N24's table of (b): the list and its number
tab = dict((m.group(1), int(m.group(2))) for m in re.finditer(r"\| (\([0-9,]+\)) \| [^|]*? \| \*\*(\d+)\*\* \| attained", n24))
assert len(tab) == 13, len(tab)
four = [l for l in tab if int(l.strip("()").split(",")[0]) >= 12]
four_sorted = ["(12,4,4,2,2)", "(14,4,2,2,2)", "(16,2,2,2,2)", "(12,6,2,2,2)"]
assert sorted(four) == sorted(four_sorted)
lines2 = ["| list of B | N24 (b) | N24 (b) without its two propositions | R20h's Statement 11, first column | its room below 501954 | the number without the two propositions (my sum) | its room (mine) |",
          "|---|---|---|---|---|---|---|"]
ok4 = True
for l, w in zip(four_sorted, wo):
    m = re.search(r"\| " + re.escape(l) + r" \| (\d+) \| [^|]*? \| (\d+) \| (\d+) \| [^|]*? \| (\d+) \|", r20h)
    first, room1, last, room2 = map(int, m.groups())
    assert TARGET - first == room1 and TARGET - last == room2
    diff = w - tab[l]
    ok4 &= first + diff <= TARGET and diff < room1
    lines2.append(f"| {l} | {tab[l]} | {w} ({diff} more) | {first} | {room1} | {first + diff} | {TARGET - first - diff} |")
open("table_r20h.md", "w", encoding="utf-8").write("\n".join(lines2) + "\n")
print("R20h's four lists without N24's two propositions (written to table_r20h.md):")
print("\n".join(lines2))
print(f"each of the four stays at most {TARGET} without the two propositions: {ok4}")
print(f"N24's differences: {[w - tab[l] for l, w in zip(four_sorted, wo)]}")
m = re.search(r"on every other modulus the row and list have at most (\d+)", Q["R20a.who"])
other = int(m.group(1))
others = [lc] + [n for s, (_, n) in number.items() if n != TARGET]
r20h_ii = int(re.search(r"other than \(6,6,4,4,4\): at most \*\*(\d+)\*\*", Q["R20h.stmt"]).group(1))
r20h_i = int(re.search(r"if B is not heavy: at most \*\*(\d+)\*\*", Q["R20h.stmt"]).group(1))
print(f"equality: the largest number of a row other than (20,2,2): {max(others)} (in all {max(others) + comb(24, 12)}); "
      f"inside the main row, not heavy: {r20h_i}; heavy with another list: {r20h_ii}")
print(f"equality: on a modulus that is not a multiple of 467775: max({other}, {r20h_ii}, {r20h_i}, {max(others)}) = "
      f"{max(other, r20h_ii, r20h_i, max(others))} outside sum 0, in all {max(other, r20h_ii, r20h_i, max(others)) + comb(24, 12)}")
print(f"equality: the largest of the ten other open rows: {max(n for s, (_, n) in number.items() if n != TARGET)}")
print(f"ALL SUMS AND FORMULAS AGREE WITH THE TEXTS: {allok}")
