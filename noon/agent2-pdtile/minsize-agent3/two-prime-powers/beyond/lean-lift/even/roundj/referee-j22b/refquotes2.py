# Referee j22b, item B: every quoted block ("> " lines), every quotation in “ ” and every phrase in straight " " of the
# text held against candidate source files (white space normalised, so line breaks are taken out).
# Prints for each quotation the files in which it stands whole; for the final texts also whether it stands whole in the
# copy as at the second looks and in the copy as returned.  Nothing is asserted about WHICH file the text names: that
# is read by the referee in place (the line number of the text is printed).
import re, sys, os

EVEN = "/home/agent3/lean/lift-check/even/"
TEXT = EVEN + "roundj/j22/result.as-at-second-look.md"
ROLES = ["t22", "r18a", "r18b", "w18", "u20", "r1444", "r1264", "r1084", "r1066", "r886"]
CAND = {}
for r in ROLES:
    CAND[r.upper()] = EVEN + "round22/%s/result.final.md" % r
CAND["N22"] = EVEN + "round23/n22/result.final.md"
CAND["brief22"] = EVEN + "round22/brief-twenty-two-COMMON.md"
CAND["briefJ"] = EVEN + "roundj/brief-j-COMMON.md"
CAND["sec41"] = "sec41.txt"
CAND["T18"] = EVEN + "round19/t18/result.final.md"
CAND["T20"] = EVEN + "round20/t20/result.final.md"
CAND["R10"] = EVEN + "rows18/r10/result.final.md"
CAND["R16A"] = EVEN + "round20/r16a/result.final.md"
CAND["J24"] = EVEN + "round24e/j24/result.final.md"
for extra in sys.argv[1:]:
    name, path = extra.split("=", 1)
    CAND[name] = path


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


src = {}
for k, p in CAND.items():
    if os.path.exists(p):
        src[k] = norm(open(p, encoding="utf-8").read())
    else:
        print("MISSING candidate file:", k, p)
second = {}
returned = {}
for k, p in CAND.items():
    for nm, store in (("result.as-at-second-look.md", second), ("result.as-returned.md", returned)):
        q = os.path.join(os.path.dirname(p), nm)
        if p.endswith("result.final.md") and os.path.exists(q):
            store[k] = norm(open(q, encoding="utf-8").read())

lines = open(TEXT, encoding="utf-8").read().split("\n")
quotes = []      # (kind, line number, text)
for i, line in enumerate(lines):
    if line.startswith("> "):
        quotes.append(("block", i + 1, norm(line[2:])))
        continue
    for m in re.finditer(r"“([^”]*)”", line):
        quotes.append(("curly", i + 1, norm(m.group(1))))
    # straight-quoted phrases outside the curly quotations
    rest = re.sub(r"“[^”]*”", " ", line)
    for m in re.finditer(r'"([^"]{6,400})"', rest):
        quotes.append(("straight", i + 1, norm(m.group(1))))

print("quotations found in the text: %d blocks, %d in curly quotes, %d phrases in straight quotes"
      % (sum(q[0] == "block" for q in quotes), sum(q[0] == "curly" for q in quotes), sum(q[0] == "straight" for q in quotes)))


def where(q):
    q2 = q
    # the text shortens some quotations with … at the end
    q2 = q2.rstrip("…")
    return [k for k, t in src.items() if q2 in t], q2


nfound = {"block": 0, "curly": 0, "straight": 0}
for kind, ln, q in quotes:
    ws, q2 = where(q)
    tag = ""
    if ws:
        nfound[kind] += 1
        marks = []
        for k in ws:
            a = "2nd:" + ("yes" if (k in second and q2 in second[k]) else ("no" if k in second else "-"))
            b = "ret:" + ("yes" if (k in returned and q2 in returned[k]) else ("no" if k in returned else "-"))
            marks.append("%s[%s,%s]" % (k, a, b))
        tag = " ".join(marks)
    else:
        tag = "NOT FOUND WHOLE in any candidate"
    print("%-8s line %3d (%4d chars) %s :: %s" % (kind, ln, len(q), tag, q[:110] + ("…" if len(q) > 110 else "")))
    if not ws and kind != "straight":
        # the pieces: split at sentence ends and report each piece
        pieces = [p for p in re.split(r"(?<=[.;:])\s+", q) if len(p) >= 12]
        for p in pieces:
            w2, _ = where(p)
            print("        piece %s :: %s" % (",".join(w2) if w2 else "NOT FOUND", p[:140]))
print("found whole in a candidate: blocks %d, curly %d, straight %d" % (nfound["block"], nfound["curly"], nfound["straight"]))
