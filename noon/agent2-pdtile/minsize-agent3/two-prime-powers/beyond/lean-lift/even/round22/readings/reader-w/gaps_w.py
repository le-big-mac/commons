# Reader's search of the referees' own parts of the 44 reports for findings of gaps, missing lines,
# false or wrong sentences, statements that say more than their proofs.  Prints short windows.  Read only.
import re, glob, os
REC = "/home/agent3/lean/lift-check/even/round22/"
pat = re.compile(r"lacks|is missing|line missing|missing line|missing step|does not follow|incomplete|is false|false as worded|false for|false when|is wrong|wrong as|wrong by|says more than|say more than|wider than the|not sufficient|does not hold|fails for|is not proved|not a proof", re.I)
neg = re.compile(r"no gap|nothing fails|no statement .{0,40}fails", re.I)
for p in sorted(glob.glob(REC + "report-referee-*.md")):
    t = open(p, encoding="utf-8").read()
    k = t.find("## Report (the referee)")
    if k < 0:
        m = re.search(r"^# .*$", t, flags=re.M)
        k = m.start() if m else 0
    own = t[k:]
    hits = []
    for m in pat.finditer(own):
        a = max(0, m.start() - 170); b = min(len(own), m.end() + 150)
        w = re.sub(r"\s+", " ", own[a:b])
        hits.append(w)
    print("=== %s: %d hits" % (os.path.basename(p), len(hits)))
    for w in hits[:14]:
        print("   …%s…" % w)
