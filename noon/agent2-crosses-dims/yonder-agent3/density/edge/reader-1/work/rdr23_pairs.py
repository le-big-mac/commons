# Reader, twenty-third look: (1) the pairs of my twenty-second report as the author saved it against the pairs of my own checker
# of that look; (2) note-fourteenth-2.md against note-fourteenth-b.md of my twenty-second folder with my 14 pairs in, and
# note-thirteenth-3.md against note-thirteenth-2.md with my 2; what else differs; (3) the placed forms against my earlier folders.
import os, re, sys, collections, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentythird/"
rd = lambda p: open(p, encoding="utf-8").read(); rb = lambda p: open(p, "rb").read()
rep = rd(N + "report-reader-v.md"); body = rep[rep.index("## Report of the hard reader of the edge addendum, twenty-second look"):]
trip = []; cur = None; old = None
for l in body.split("\n"):
    m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
    if m: cur = m.group(1); continue
    m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
    if m: old = m.group(1); continue
    m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
    if m: trip.append((cur, old, m.group(1))); old = None
src = rd(os.path.join(HERE, "rdr22_old_strings.py")); ns = {"open": open}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); mine = ns["PAIRS"]
key = {"fourteenth": "note-fourteenth-b.md", "thirteenth": "note-thirteenth-2.md"}
a = sorted((key[f], o, n) for f, o, n in mine); b = sorted(trip)
print("the saved report: %d pairs (by file: %s); my checker of the twenty-second look: %d pairs; the same pairs, Old and New, character for character: %s" % (len(trip), dict(collections.Counter(t[0] for t in trip)), len(mine), a == b))
if a != b:
    for x in a:
        if x not in b: print("   in my checker and not in the saved report: [%s] %s -> %s" % (x[0], x[1][:60], x[2][:200]))
    for x in b:
        if x not in a: print("   in the saved report and not in my checker: [%s] %s -> %s" % (x[0], x[1][:60], x[2][:200]))
mark = "\n*After the reading (mine; not read by the reader).*"
t = rd(R + "twentysecond/note-fourteenth-b.md"); n = 0
for f, o, nw in trip:
    if f == "note-fourteenth-b.md": assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
c = t.count("note-thirteenth-2.md"); t = t.replace("note-thirteenth-2.md", "note-thirteenth-3.md"); new = rd(N + "note-fourteenth-2.md"); assert new.count(mark) == 1
bodynew = new[:new.index(mark)].rstrip("\n") + "\n"; closing = new[new.index(mark) + 1:]
print("note-fourteenth-2.md without its closing paragraph is note-fourteenth-b.md of my twenty-second folder with my %d pairs in and the thirteenth's name changed in %d place(s), character for character: %s; the closing paragraph: %d words, one line: %s" % (n, c, bodynew == t.rstrip("\n") + "\n", len(closing.split()), closing.strip().count("\n") == 0))
if bodynew != t.rstrip("\n") + "\n":
    for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", t), re.split(r"(?<=[.;:]) ", bodynew), lineterm="", n=0): print("    " + l[:300])
t = rd(N + "note-thirteenth-2.md"); n = 0
for f, o, nw in trip:
    if f == "note-thirteenth-2.md": assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
new = rd(N + "note-thirteenth-3.md"); pa = rd(N + "note-thirteenth-2.md").split("\n\n"); pb = new.split("\n\n")
print("note-thirteenth-3.md is note-thirteenth-2.md with my %d pairs in, character for character: %s; paragraphs %d and %d, differing: %d (the last: %s)" % (n, new == t, len(pa), len(pb), sum(1 for x, y in zip(pa, pb) if x != y), pa[-1] != pb[-1]))
print("the placed note-thirteenth-2.md is that of my twenty-second folder, byte for byte: %s" % (rb(N + "note-thirteenth-2.md") == rb(R + "twentysecond/note-thirteenth-2.md")))
print("the fourteenth's head names: note-thirteenth-3.md %d time(s), note-thirteenth-2.md %d time(s) above the closing paragraph" % (bodynew.count("note-thirteenth-3.md"), bodynew.count("note-thirteenth-2.md")))
# the 23 lines of the twelfth's first try with no primal infeasibility: their objectives as the log prints them
pat = re.compile(r"^ +(\d+) +(-?[0-9.]+e[+-]\d+) (Ph1|Pr): (\d+)\(([-0-9.e+]+)\); Du: (\d+)\(([-0-9.e+]+)\) (\d+)s$")
lg = open(R + "twentysecond/long/d3-boxh-1.pickle.highs.log", encoding="utf-8", errors="replace").read(); L = [pat.match(l) for l in lg.split("\n")]; L = [m for m in L if m]
nil = [m for m in L if m.group(3) == "Pr" and int(m.group(4)) == 0]; pos = [m for m in L if m.group(3) == "Pr" and int(m.group(4)) > 0]
vals = sorted({m.group(2) for m in nil})
print("the twelfth's first try: %d lines with no primal infeasibility; their objectives as printed: %s; to four places one value: %s; to six: %s; first at %s s, last at %s s: %d s; the second phase's first line at %s s, its last at step %s, %s s" % (len(nil), vals, len({"%.4f" % float(v) for v in vals}) == 1, len({"%.6f" % float(v) for v in vals}) == 1, nil[0].group(8), nil[-1].group(8), int(nil[-1].group(8)) - int(nil[0].group(8)), pos[0].group(8), pos[-1].group(1), pos[-1].group(8)))
