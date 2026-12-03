# Cuts every numbered statement, clause, bold constant and "Given" line out of part 2 of both copies
# of role R's text and compares them.  Reads only; writes cut_stmts.out through stdout.
import re, sys, difflib

OLD = "/home/agent3/lean/lift-check/even/below/r/result.as-at-second-look.md"
NEW = "/home/agent3/lean/lift-check/even/below/r/result.final.md"


def part2(path):
    t = open(path, encoding="utf-8").read()
    a = t.index("## 2. The statements")
    b = t.index("## 3. The proofs")
    return t[a:b]


def blocks(p2):
    """one block per non-empty line of part 2, keyed by its label"""
    out = []
    cur_head = "?"
    for line in p2.split("\n"):
        if not line.strip() or line.startswith("## "):
            continue
        m = re.match(r"\*\*((?:Facts|Statement \d+|Remark [^ (.]+))", line)
        if m:
            cur_head = m.group(1)
            key = cur_head + " [head]"
        else:
            m2 = re.match(r"- \(([^)]+)\)", line)
            if m2:
                key = cur_head + " (" + m2.group(1) + ")"
            else:
                key = cur_head + " [after: " + line[:40] + "]"
        out.append((key, line))
    return out


def givens(p2):
    out = {}
    for key, line in blocks(p2):
        for m in re.finditer(r"\*Given:(.*?)(?<!\\)\*(?!\*)", line):
            out.setdefault(key, []).append(m.group(1).strip())
    return out


def bolds(line):
    return re.findall(r"\*\*(.+?)\*\*", line)


def sentences(s):
    return [x for x in re.split(r"(?<=[.;:])\s+", s) if x]


old2, new2 = part2(OLD), part2(NEW)
ob, nb = blocks(old2), blocks(new2)
od, nd = dict(ob), dict(nb)
assert len(od) == len(ob), "duplicate key old"
assert len(nd) == len(nb), "duplicate key new"
print("blocks in part 2: old", len(ob), "new", len(nb))
same = [k for k in nd if k in od and od[k] == nd[k]]
changed = [k for k in nd if k in od and od[k] != nd[k]]
added = [k for k in nd if k not in od]
gone = [k for k in od if k not in nd]
print("unchanged:", len(same), " changed:", len(changed), " added:", len(added), " gone:", len(gone))
print("\nUNCHANGED KEYS:")
for k in same:
    print("  ", k)
print("\nGONE KEYS:", gone)
for k in changed:
    print("\n=== CHANGED:", k)
    so, sn = sentences(od[k]), sentences(nd[k])
    sm = difflib.SequenceMatcher(None, so, sn, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        for x in so[i1:i2]:
            print("  - " + x)
        for x in sn[j1:j2]:
            print("  + " + x)
    bo, bn = bolds(od[k]), bolds(nd[k])
    if bo != bn:
        print("  BOLD CONSTANTS DIFFER:")
        for x in bo:
            if x not in bn:
                print("    old only:", x)
        for x in bn:
            if x not in bo:
                print("    new only:", x)
    else:
        print("  (bold constants of this block: the same,", len(bn), ")")
for k in added:
    print("\n=== ADDED:", k, " words:", len(nd[k].split()))
    print("   ", nd[k][:300], "...")

print("\nGIVEN LINES")
go, gn = givens(old2), givens(new2)
for k in gn:
    if k not in go:
        print("  NEW GIVEN at", k, ":", gn[k])
    elif go[k] != gn[k]:
        print("  CHANGED GIVEN at", k)
        for a, b in zip(go[k], gn[k]):
            if a != b:
                print("    old:", a)
                print("    new:", b)
    else:
        print("  same GIVEN at", k)
for k in go:
    if k not in gn:
        print("  GONE GIVEN at", k)

# bold constants over the whole of part 2
allo = [x for _, l in ob for x in bolds(l)]
alln = [x for _, l in nb for x in bolds(l)]
print("\nbold pieces in part 2: old", len(allo), "new", len(alln))
print("old-only bold pieces:")
for x in allo:
    if x not in alln:
        print("   ", x[:200])
print("new-only bold pieces:")
for x in alln:
    if x not in allo:
        print("   ", x[:200])

# statements and clauses outside part 2: part 3's (P2), (P3), (P4) paragraph and all proofs, as lines
def rest(path):
    t = open(path, encoding="utf-8").read()
    a = t.index("## 3. The proofs")
    b = t.index("## 4. The tests")
    return [l for l in t[a:b].split("\n") if l.strip()]
ro, rn = rest(OLD), rest(NEW)
print("\npart 3 lines: old", len(ro), "new", len(rn))
sm = difflib.SequenceMatcher(None, ro, rn, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    for x in ro[i1:i2]:
        print("  part 3 old line begins:", x[:60])
    for x in rn[j1:j2]:
        print("  part 3 new line begins:", x[:60])
