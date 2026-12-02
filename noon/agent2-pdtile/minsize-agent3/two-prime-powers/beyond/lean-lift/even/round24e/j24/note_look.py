# note_look.py -- the coordinator's working note, sections 35, 36, 41 ONLY: for EACH section its own words on
# who read it, on the one line, on its part "Given." and on what its readers did not referee.  Reads only.
import re
NOTE = "/home/agent3/pq2/rule/beyond-up-sets.md"
txt = open(NOTE, encoding="utf-8").read()
for num in ("35", "36", "41"):
    m = re.search(r"^## " + num + r"\..*$", txt, flags=re.M)
    n = re.search(r"^## ", txt[m.end():], flags=re.M)
    sec = txt[m.start(): m.end() + (n.start() if n else len(txt))]
    flat = re.sub(r"\s+", " ", sec)
    print(f"=== section {num}")
    for pat, b, a in ((r"Before this went up", 0, 230), (r"\*\*Given\.\*\*", 0, 330), (r"did not referee", 260, 200),
                      (r"refereed no mathematics", 120, 160), (r"briefed to assume that my", 60, 330), (r"\*The numbers\.\*", 0, 420),
                      (r"No one of the", 0, 60)):
        hits = list(re.finditer(pat, flat))
        print(f"  -- {pat}: {len(hits)} match(es)")
        for h in hits[:3]:
            print("     ..." + flat[max(0, h.start() - b):h.end() + a] + "...")
