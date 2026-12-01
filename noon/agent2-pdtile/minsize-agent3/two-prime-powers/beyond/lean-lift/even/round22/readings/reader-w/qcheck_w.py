# Reader's check of quotations: every stretch in straight double quotation marks in the four source
# texts is searched (exact substring) in the records.  For report files the referee's own part is
# the text after the first line "## Report (the referee)" (or, failing that, after the first "# " heading
# that follows the "---" line).  Read only; prints to stdout.
import re, sys, glob, os

SRC = "/home/agent3/pq2/rule-drafts/round-sec41/"
REC = "/home/agent3/lean/lift-check/even/round22/"
sources = ["section-41.draft.md", "pieces41.md", "index-line41.txt", "owner-note41.txt"]

def load(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

files = {}
for d in ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]:
    for v in ["result.final.md", "result.as-returned.md", "result.as-at-second-look.md"]:
        files[d + "/" + v] = load(REC + d + "/" + v)
for p in sorted(glob.glob(REC + "report-referee-*.md")):
    t = load(p)
    name = os.path.basename(p)
    k = t.find("## Report (the referee)")
    if k < 0:
        # first-look reports: own part after the message; find the first "# " heading after "---"
        m = re.search(r"^# .*$", t, flags=re.M)
        k = m.start() if m else 0
        files[name + " [own part, by first # heading]"] = t[k:]
        files[name + " [message part]"] = t[:k]
    else:
        files[name + " [own part]"] = t[k:]
        files[name + " [message part]"] = t[:k]
for p in ["plan/plan22.md", "brief-twenty-two-COMMON.md", "searches-in-print.md"]:
    files[p] = load(REC + p)
for p in sorted(glob.glob(REC + "brief-twenty-two-*.md")):
    files[os.path.basename(p)] = load(p)
for p in sorted(glob.glob(REC + "report-*-after-referees.md")) + sorted(glob.glob(REC + "report-*-last.md")):
    files[os.path.basename(p)] = load(p)

def norm(s):
    return re.sub(r"\s+", " ", s)

nfiles = {k: norm(v) for k, v in files.items()}

for s in sources:
    t = load(SRC + s)
    quotes = re.findall(r'"([^"\n]+)"', t)
    print("=====", s, "quotes:", len(quotes))
    for q in quotes:
        hits = [k for k, v in nfiles.items() if norm(q) in v]
        fin = [h for h in hits if h.endswith("result.final.md")]
        own = [h for h in hits if "own part" in h]
        msg = [h for h in hits if "message part" in h]
        other = [h for h in hits if h not in fin and h not in own and h not in msg and "result.as-" not in h]
        print("Q: \"%s\"" % q)
        print("   finals:", ", ".join(fin) if fin else "NONE")
        print("   referees' own parts:", ", ".join(own) if own else "none")
        if msg:
            print("   message parts:", ", ".join(msg))
        if other:
            print("   other:", ", ".join(other))
