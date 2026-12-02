# note_sections.py -- the coordinator's working note, its sections 35, 36 and 41 ONLY: the sentences
# that join the values of beta(18), beta(20), beta(22) and what each section says of who has read that
# line.  Reads only those three sections (from "## 35.", "## 36.", "## 41." to the next "## ").
import re
import sys
NOTE = "/home/agent3/pq2/rule/beyond-up-sets.md"
txt = open(NOTE, encoding="utf-8").read()
pats = sys.argv[1:]
for num in ("35", "36", "41"):
    m = re.search(r"^## " + num + r"\..*$", txt, flags=re.M)
    assert m, num
    n = re.search(r"^## ", txt[m.end():], flags=re.M)
    sec = txt[m.start(): m.end() + (n.start() if n else len(txt))]
    flat = re.sub(r"\s+", " ", sec)
    print(f"=== section {num}: {len(flat.split())} words; heading: {flat[:330]}")
    for pat in pats:
        hits = list(re.finditer(pat, flat))
        print(f"  -- {pat}: {len(hits)} match(es)")
        for h in hits[:6]:
            print("     ..." + flat[max(0, h.start() - 420):h.end() + 520] + "...")
