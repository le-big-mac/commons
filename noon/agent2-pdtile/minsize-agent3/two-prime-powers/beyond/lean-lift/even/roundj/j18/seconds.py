# Which quoted blocks are whole in the copies as at the second looks (and as returned)?  (role J18)
# A block that is not whole is cut into pieces at ". ", "; ", ": " and at brackets; every piece of twelve
# characters or more is searched in the copy; the pieces that are not there are newer than that copy.
import json, re
ROOT = "/home/agent3/lean/lift-check/even/"
D = {"T18": "round19/t18/", "R14a": "rows18/r14a/", "R10": "rows18/r10/", "R8": "rows18/r8/"}
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
sec = {k: flat(d + "result.as-at-second-look.md") for k, d in D.items()}
ret = {k: flat(d + "result.as-returned.md") for k, d in D.items()}
q = json.load(open("quotes.json"))
def pieces(s):
    out = []
    for p in re.split(r"(?<=[.;:])\s+|\s+(?=\()|(?<=\))\s+", s):
        p = p.strip()
        if len(p) >= 12: out.append(p)
    return out
res = {}
print("| block | text | words | whole as at the second looks | whole as returned | pieces not in the second-look copy (of those of twelve characters or more) |")
print("|---|---|---|---|---|---|")
nw = 0
for key, v in q.items():
    k = v["text"]; b = v["block"]
    if k not in D: continue        # blocks of other texts and of reports: no second-look copy is held against them
    w2 = b in sec[k]; w1 = b in ret[k]
    ps = pieces(b)
    miss2 = [p for p in ps if p not in sec[k]]
    miss1 = [p for p in ps if p not in ret[k]]
    res[key] = {"whole2": w2, "whole1": w1, "missing2": miss2, "n_pieces": len(ps), "missing1_count": len(miss1)}
    if not w2: nw += 1
    print("| %s | %s | %d | %s | %s | %s |" % (key, k, len(b.split()), "yes" if w2 else "NO", "yes" if w1 else "no",
          ("%d of %d: " % (len(miss2), len(ps)) + " ¦ ".join("“" + (p if len(p) < 150 else p[:110] + " … " + p[-30:]) + "”" for p in miss2)) if miss2 else ("—" if w2 else "0 of %d (the pieces are there; their joining is not)" % len(ps))))
json.dump(res, open("seconds.json", "w"), ensure_ascii=False, indent=0)
print("RESULT seconds:", len(res), "blocks of the four final texts;", nw, "not whole in the copy as at the second looks;", sum(1 for r in res.values() if r["whole1"]), "whole in the copy as returned")
