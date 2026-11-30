# Reader's second look: (a) the heads of T18's Remark N18' and Corollary M' and its part 0 against the section's new
# sentences; (b) are the 756 multisets of the family tests different from the twelve; (c) stretches of the built
# section and of the pieces; (d) the picture's rows marked exact.
import re, sys, json, itertools, random
E = "/home/agent3/lean/lift-check/even/"
D = "/home/agent3/pq2/rule-drafts/round-sec35/"
t18 = open(E + "round19/t18/result.final.md", encoding="utf-8").read()
lines = t18.split("\n")
headN = next(l for l in lines if l.startswith("**Remark N18′"))
headM = next(l for l in lines if l.startswith("**Corollary M′"))
part0 = next(l for l in lines if l.startswith("**The full statement does not close"))
def has(text, s):
    return text.count(s)
print("(a) head of Remark N18′ up to its Given:", headN[:headN.index("*Given")][:900])
print("    head of Corollary M′ up to its Given:", headM[:headM.index("*Given")][:900])
for s in ["which is not an independent reading", "the first referee's", "the list behind (i) was recomputed by the second referee as well"]:
    print("    N18′ head has", repr(s), has(headN, s))
for s in ["which is not an independent reading", "the second referee's", "and the first referee's", "read since by the second referee, whose section 5 it is, at its second look", "Remarks E666′ and N18′ (iii), both added after the reports"]:
    print("    M′ line has", repr(s), has(headM, s))
i = part0.index("**What the second looks did not read**")
print("    part 0, what the second looks did not read:", part0[i:i + 420])
j = part0.index("The third: \"The revised text outside my part")
print("    …", part0[j:j + 260])
# (b)
sys.path.insert(0, ".")
import twist18, fam18
twelve = [tuple(sorted(B)) for _, B in twist18.placements(E + "eighteen/lift18.out") + twist18.OTHERS]
def family(BASE, seed):
    rng = random.Random(seed)
    choices = [(U, V) for U in itertools.combinations(range(9), 2) for V in itertools.combinations(range(9), 2)
               if not (set(U) & set(V)) and U < V]
    perms = [rng.sample(range(2, 7), 5) for _ in choices]
    out = []
    for ci, (U, V) in enumerate(choices):
        rest = [i for i in range(9) if i not in U and i not in V]
        cls = {i: 0 for i in U}; cls.update({i: 1 for i in V}); cls.update({i: c for i, c in zip(rest, perms[ci])})
        B = []
        for i in range(9):
            x = fam18.crt(BASE[i], cls[i]); B += [x, x]
        out.append(tuple(sorted(B)))
    return out
f1 = family([12, 140, 153, 241, 248, 304, 340, 356, 384], 1830)
f2 = family(sorted(x % 405 for x in [81, 353, 650, 730, 901, 1757, 1869, 1947, 2773]), 1831)
# the same multisets as the runs counted? compare with a printed line of each run
def printed(files):
    got = {}
    for f in files:
        for l in open(f):
            mm = re.match(r"(\d+) U=(\[[0-9, ]+\]) V=(\[[0-9, ]+\]) rest classes (\[[0-9, ]+\])", l)
            if mm:
                got[int(mm.group(1))] = (eval(mm.group(2)), eval(mm.group(3)), eval(mm.group(4)))
    return got
print("(b) family 1:", len(f1), "multisets, distinct", len(set(f1)), "; equal to one of the twelve:", sum(1 for B in f1 if B in twelve))
print("    family 2:", len(f2), "multisets, distinct", len(set(f2)), "; equal to one of the twelve:", sum(1 for B in f2 if B in twelve))
print("    both families together distinct:", len(set(f1) | set(f2)), "; lines printed by the runs:", len(printed(["fam18-0.out", "fam18-1.out"])), len(printed(["fam18b-0.out", "fam18b-1.out"])))
# the same up to the residues modulo 7 of the classes (a renaming of the classes modulo 7 by an affine map is not tried)
# (c)
built = open(D + "section-35.built.md.txt", encoding="utf-8").read()
draft = open(D + "section-35.draft.md", encoding="utf-8").read()
rep = open(D + "report-reader-numbers.md", encoding="utf-8").read()
for s in ["stands as proved given the four texts as they state their theorems"]:
    print("(c) my first report has", repr(s), rep.count(s))
for s in ["The signings of III outside N′(B) are at most 4·(572 + m_Q) ≤ 2320 (Lemma W; m_Q ≤ 8 counts signings of twelve of the elements)",
          "of each 378, 117 have least overlap 0 and can be lifted, 162 have 16, 90 have 32 and 9 have 64.",
          "were read at the second looks by the referee who drew them alone, the first and the second,"]:
    print("    draft has", repr(s[:70]), draft.count(s), "; built has", built.count(s))
# (d)
d = json.load(open("/home/agent3/signspicture/v7/data.json"))
print("(d) picture rows marked exact:", [r["m"] for r in d["rows"] if r.get("kind") == "exact"], "; all m:", [r["m"] for r in d["rows"]][:3], "…", [r["m"] for r in d["rows"]][-2:])
