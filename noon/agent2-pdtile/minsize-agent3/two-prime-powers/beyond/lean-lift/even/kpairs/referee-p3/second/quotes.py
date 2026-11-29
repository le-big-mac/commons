import sys, re
rep = open(sys.argv[1], encoding="utf-8").read()
rep_n = re.sub(r"\s+", " ", rep.replace("**", "").replace("\n- ", " ").replace("\n  - ", " "))
cur = open(sys.argv[2], encoding="utf-8").read().split("\n")
def check(label, text):
    segs = text.split('"'); ok = bad = 0; bads = []
    for i in range(1, len(segs), 2):
        q = segs[i].strip()
        if len(q) < 25: continue
        qn = re.sub(r"\s+", " ", q)
        if qn in rep_n or qn.rstrip(".;") in rep_n: ok += 1
        else: bad += 1; bads.append(q[:150])
    print(label, ": quoted pieces of 25 characters or more found in the report:", ok, "; not found:", bad)
    for b in bads: print("    NOT FOUND:", b)
check("head paragraph (line 3)", cur[2])
check("section 3 item (lines 125-132)", " ".join(cur[124:132]))
