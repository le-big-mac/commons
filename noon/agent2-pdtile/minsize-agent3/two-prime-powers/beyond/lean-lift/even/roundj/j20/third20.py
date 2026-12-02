# Role J20: the blocks of the three texts that had a third look (R16a, R866, R1064), held against the copy that those
# looks read (result.after-last-replacements.md): which pieces are newer than that copy too.
import re, json
EV = "/home/agent3/lean/lift-check/even/"
q = json.load(open("quotes20.json", encoding="utf-8"))
def flat(t): return " ".join(t.split())
def sentences(s):
    parts = re.split(r"(?<=[.;:])\s+|(?=\()|(?<=\))\s*", s)
    return [p.strip() for p in parts if len(p.strip()) >= 12]
for name, r in [("R16a", "r16a"), ("R866", "r866"), ("R1064", "r1064")]:
    t3 = open(EV + "round20/%s/result.after-last-replacements.md" % r, encoding="utf-8").read()
    f3 = flat(t3)
    for qid, b in q.items():
        if b["text"] != name:
            continue
        whole = all(l in t3 for l in b["lines"])
        miss = [p for l in b["lines"] for p in sentences(l) if p not in f3]
        print("%-16s %-6s whole in the copy read at the third looks: %-3s; pieces not there: %d of %d; not whole at the second looks: %s"
              % (qid, name, "yes" if whole else "NO", len(miss), b["pieces"], "yes" if not b["whole_second"] else "no"))
        for p in miss:
            print("       - %s" % p[:300])
