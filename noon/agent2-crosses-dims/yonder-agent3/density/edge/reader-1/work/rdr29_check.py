# Reader, twenty-ninth look: (1) the three drafts against the forms of my twenty-eighth look with the author's 9 changes;
# (2) those forms against the drafts of that look with my pairs of that look; (3) the figures of the four sentences against
# bound-2.out; (4) every word in the three drafts that counts forms, looks or files of the note on the floor.
import os, re, collections, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentyninth/"
rd = lambda p: open(p, encoding="utf-8", errors="replace").read(); rb = lambda p: open(p, "rb").read()
trip = []; cur = None; old = None
for l in rd(N + "floor3-3-mine.txt").split("\n"):
    m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
    if m: cur = m.group(1); continue
    if l.startswith("- **Old:** "): old = l[len("- **Old:** "):]; continue
    if l.startswith("- **New:** "): trip.append((cur, old, l[len("- **New:** "):])); old = None
print("the author's changes: %d, by file %s" % (len(trip), dict(collections.Counter(t[0] for t in trip))))
for std, drf in (("note-floor3-2.md", "note-floor3-3-draft.md"), ("about-this-copy-r.md", "about-this-copy-s-draft.md"), ("page-sentences-fourteenth-d.txt", "page-sentences-fourteenth-e-draft.txt")):
    t = rd(N + "as-they-stood/" + std); n = 0; bad = 0
    for f, o, nw in trip:
        if f != drf: continue
        c = t.count(o); bad += (c != 1)
        if c == 1: t = t.replace(o, nw); n += 1
    new = rd(N + drf)
    print("(1) %s is %s with the author's %d changes (Olds not exactly once: %d), character for character: %s" % (drf, std, n, bad, t == new))
    if t != new:
        for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", t), re.split(r"(?<=[.;:]) ", new), lineterm="", n=0): print("      " + l[:400])
def pairs_of(text):
    tr = []; c = None; o = None
    for l in text.split("\n"):
        m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
        if m: c = m.group(1); continue
        m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
        if m: o = m.group(1); continue
        m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
        if m: tr.append((c, o, m.group(1))); o = None
    return tr
src = rd(os.path.join(HERE, "rdr28_old_strings.py")); ns = {}; exec(src[src.index("O_c = "):src.index("bad = 0")], ns)
key = {"note": ("note-floor3.md", "note-floor3-2.md"), "page": ("page-sentences-fourteenth-d-draft.txt", "page-sentences-fourteenth-d.txt"), "about": ("about-this-copy-r-draft.md", "about-this-copy-r.md")}
for k, (d28, std) in key.items():
    t = rd(R + "twentyeighth/" + d28); n = 0
    for f, o, nw in ns["PAIRS"]:
        if f == k: assert t.count(o) == 1; t = t.replace(o, nw); n += 1
    print("(2) %s is %s of my twenty-eighth folder with my %d pairs of that look in, character for character: %s" % (std, d28, n, t == rd(N + "as-they-stood/" + std)))
b = rd(N + "long/bound-2.out"); g = re.findall(r"^round (\d+): (\d+) columns kept; the kept programme's value less a seventh of the cells: ([0-9.]+) centres a cube .*columns set aside that would come in: (\d+) \(the least reduced cost (\S+)\); (\d+) s$", b, re.M)
print("(3) bound-2.out: rounds ended: %s; depth: %s; stopped: %s" % (g, re.search(r"^depth (\d+), cubes of sides \[(\d+)\] .* beams of sides \[([0-9, ]+)\]", b).groups(), re.search(r"^STOPPED BY ME.*?\(", b, re.M).group(0)))
note = rd(N + "note-floor3-3-draft.md")
for s in ("floors of 2.517411 and 2.559064 after its two rounds", "784,873 and then 461,151 columns set aside that would come in", "-7.016e+06 and -4.134e+09", "I stopped it in its third round", "of 15 December"):
    print("    in the draft: %s: %s" % (s, s in note))
for nm in ("sift_bound.py", "floor_look.py", "floor_sift.py", "make_floor_sift.py"):
    t = rd(N + "long/" + nm); print("    %s: its head is dated %s; names sift_bound.py: %d time(s); names floor_look.py: %d" % (nm, re.search(r"agent3, (\d+ \w+ \d+)", t).group(1), t.count("sift_bound"), t.count("floor_look")))
for f in ("note-floor3-3-draft.md", "about-this-copy-s-draft.md", "page-sentences-fourteenth-e-draft.txt"):
    t = rd(N + f); print("(4) %s: names of the note's forms: %s" % (f, dict(collections.Counter(re.findall(r"note-floor3(?:-[0-9])?(?:-draft)?\.md", t)))))
    for m in re.finditer(r"[^.;(]*(second form|first form|third form|first two forms|two looks|at one look|a look of its own|looks of their own|twenty-eighth|twenty-ninth)[^.;)]*[.;)]", t):
        s = m.group(0).strip()
        if "floor" in s or "twenty-eighth" in s or "twenty-ninth" in s or "their own" in s: print("      " + s[:330])
