"""Cut the numbered statements, their clauses, the constants and every "Given" out of the two copies and compare."""
import re
import sys
import difflib

OLD = "../../sb/result.as-at-second-look.md"
NEW = "../../sb/result.final.md"


def section(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


def pieces(text):
    out = []
    sec2 = section(text, "## 2. The statements", "## 3. The proofs")
    for line in sec2.split("\n"):
        line = line.strip()
        if not line or line.startswith("## "):
            continue
        if line.startswith("**Remarks.**"):
            # remarks are not numbered statements; keep their "Given" parts only (below)
            continue
        m = re.match(r"\*\*(Lemma \d|Theorem \d)[^*]*\*\*", line)
        if m:
            name = m.group(1)
            g = re.search(r"\*Given: (.*?)\*(?= Let| For|$)", line)
            if g:
                out.append((name + " Given", g.group(1)))
                rest = line[:g.start()] + line[g.end():]
            else:
                rest = line
            out.append((name + " head and body", rest))
        else:
            out.append(("clause/formula", line))
    return out


def givens(text):
    """every '*Given:*' / '*Given, ...:*' / '*It does not reach:*' marked piece outside the heads of the statements"""
    flat = text.replace("\n", " ")
    res = []
    for m in re.finditer(r"\*(Given[^*:]*|It does not reach):\*", flat):
        res.append((m.group(1), flat[m.start():m.start() + 330]))
    return res


def numbers(s):
    return re.findall(r"\d[\d,]*\.?\d*", s)


old = open(OLD, encoding="utf-8").read()
new = open(NEW, encoding="utf-8").read()
po, pn = pieces(old), pieces(new)
print("pieces of part 2 (statements, clauses, formula lines): old", len(po), "new", len(pn))
so = [p[1] for p in po]
sn = [p[1] for p in pn]
sm = difflib.SequenceMatcher(None, so, sn, autojunk=False)
nchanged = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    nchanged += 1
    print("=" * 100)
    print("CHANGE", tag, "old pieces", i1, i2, "new pieces", j1, j2)
    for a, b in zip(range(i1, i2), range(j1, j2)):
        print("  kind:", po[a][0], "/", pn[b][0])
        wo = po[a][1].split(" ")
        wn = pn[b][1].split(" ")
        s2 = difflib.SequenceMatcher(None, wo, wn, autojunk=False)
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t == "equal":
                continue
            print("   ", t.upper())
            print("      OLD: ...", " ".join(wo[max(0, a1 - 12):a2 + 6]))
            print("      NEW: ...", " ".join(wn[max(0, b1 - 12):b2 + 6]))
        no, nn = numbers(po[a][1]), numbers(pn[b][1])
        print("   numbers only in old:", sorted(set(no) - set(nn)))
        print("   numbers only in new:", sorted(set(nn) - set(no)))
    if (i2 - i1) != (j2 - j1):
        print("  unpaired: old", so[i1:i2][(j2 - j1):], "new", sn[j1:j2][(i2 - i1):])
print("=" * 100)
print("changed groups of pieces in part 2:", nchanged)

# the remarks line, apart
ro = [l for l in section(old, "## 2. The statements", "## 3. The proofs").split("\n") if l.startswith("**Remarks.**")]
rn = [l for l in section(new, "## 2. The statements", "## 3. The proofs").split("\n") if l.startswith("**Remarks.**")]
print("remarks lines: old", len(ro), "new", len(rn), "equal:", ro == rn)

go, gn = givens(old), givens(new)
print()
print("marked 'Given'/'It does not reach' pieces outside the statement heads: old", len(go), "new", len(gn))
for k, s in gn:
    print("  NEW:", s[:330])
    print()
for k, s in go:
    print("  OLD:", s[:330])

# the head: title and first paragraph
for name, a, b in (("title", old.split("\n")[0], new.split("\n")[0]),
                   ("first paragraph", old.split("\n")[2], new.split("\n")[2])):
    wo, wn = a.split(" "), b.split(" ")
    s2 = difflib.SequenceMatcher(None, wo, wn, autojunk=False)
    print()
    print("HEAD:", name, "equal:", a == b)
    for t, a1, a2, b1, b2 in s2.get_opcodes():
        if t == "equal":
            continue
        print("   ", t.upper())
        print("      OLD: ...", " ".join(wo[max(0, a1 - 8):a2 + 5]))
        print("      NEW: ...", " ".join(wn[max(0, b1 - 8):b2 + 5]))

# part 0, item 4 (the numbers; what the table's tail may take)
def item4(text):
    i = text.index("4. **The numbers**")
    j = text.index("5. **Against the counts from below.**")
    return text[i:j]
print()
print("part 0, item 4 equal in both copies:", item4(old) == item4(new))
# table (D) rows
def tableD(text):
    i = text.index("**(D) The table")
    j = text.index("The terms at m = 40")
    rows = [l for l in text[i:j].split("\n") if re.match(r"\| \d+ \|", l)]
    return rows
print("table (D): rows old", len(tableD(old)), "new", len(tableD(new)), "equal:", tableD(old) == tableD(new))
