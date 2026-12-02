# Two-way comparison of the quoted blocks of the four final texts with the same passages of the copies as at
# the second looks (role J18, after the reports: referee j18a's change 4): what was put in AND what was taken out.
# The passage of the copy is found by the block's own start and end markers (or, where the start marker is itself
# newer, by its first words); the comparison is by words (difflib).
import json, re, difflib
ROOT = "/home/agent3/lean/lift-check/even/"
D = {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
sec = {k: flat(d + "result.as-at-second-look.md") for k, d in D.items()}
q = json.load(open("quotes.json"))
print("| block | text | found in the copy as at the second looks | words put in since | words taken out since |")
print("|---|---|---|---|---|")
n_diff = 0; n_same = 0; n_nf = 0
for key, v in q.items():
    k = v["text"]
    if k not in D: continue
    t = sec[k]; blk = v["block"]
    if blk in t: n_same += 1; continue
    s, e = v["start"], v["end"]
    a = -1
    for cut in (len(s), 60, 40, 25):
        ss = s[:cut]
        if t.count(ss) == 1: a = t.index(ss); break
    if a < 0:
        n_nf += 1
        print("| %s | %s | no: the passage does not begin there with these words | — | — |" % (key, k)); continue
    b = t.find(e, a + 10)
    if b < 0: b = a + len(blk) + 400
    old = t[a:b].split(); new = blk.split()
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    put, out = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("replace", "delete") and i2 > i1: out.append(" ".join(old[i1:i2]))
        if tag in ("replace", "insert") and j2 > j1: put.append(" ".join(new[j1:j2]))
    n_diff += 1
    def show(L):
        # a bar inside a cell is written with a backslash before it, so that the table keeps its columns
        return " ¦ ".join("“" + (x if len(x) < 170 else x[:120] + " … " + x[-40:]).replace("|", "\\|") + "”" for x in L) if L else "—"
    print("| %s | %s | yes | %s | %s |" % (key, k, show(put), show(out)))
print("RESULT twoway: of the blocks of the four final texts, %d whole in the copy as at the second looks, %d compared in both directions, %d not found there" % (n_same, n_diff, n_nf))
