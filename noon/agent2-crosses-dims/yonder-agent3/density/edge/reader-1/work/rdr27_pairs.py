# Reader, twenty-seventh look: (1) my twenty-sixth report as saved against my own checker of that look; (2) the four forms that
# I read then, with 10 of my 11 pairs in and then the author's 11 changes: are they the four drafts, character for character;
# (3) the forms "as read" against my twenty-sixth folder.
import os, re, collections, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentyseventh/"
rd = lambda p: open(p, encoding="utf-8").read(); rb = lambda p: open(p, "rb").read()
def pairs_of(text):
    trip = []; cur = None; old = None
    for l in text.split("\n"):
        m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
        if m: cur = m.group(1); continue
        m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
        if m: old = m.group(1); continue
        m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
        if m: trip.append((cur, old, m.group(1))); old = None
    return trip
rep = rd(N + "report-reader-z.md"); z = pairs_of(rep[rep.index("## Report of the hard reader of the edge addendum, twenty-sixth look"):])
src = rd(os.path.join(HERE, "rdr26_old_strings.py")); ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns)
key = {"fourteenth": "note-fourteenth-4.md", "note": "note-depth4-look-2.md", "page": "page-sentences-fourteenth-b.txt", "about": "about-this-copy-p.md"}
print("(1) my twenty-sixth report as saved: %d pairs, by file %s; the same as my checker's %d, Old and New, character for character: %s" % (len(z), dict(collections.Counter(t[0] for t in z)), len(ns["PAIRS"]), sorted(z) == sorted((key[f], o, n) for f, o, n in ns["PAIRS"])))
mine = pairs_of(rd(N + "after-z-mine.txt")); print("    the author's own changes: %d, by file %s" % (len(mine), dict(collections.Counter(t[0] for t in mine))))
draft = {"note-fourteenth-4.md": "note-fourteenth-5-draft.md", "note-depth4-look-2.md": "note-depth4-look-3-draft.md", "page-sentences-fourteenth-b.txt": "page-sentences-fourteenth-c-draft.txt", "about-this-copy-p.md": "about-this-copy-q-draft.md"}
skip = "*After the twenty-fifth look (mine; not read by the reader).*"
for f, d in draft.items():
    t = rd(N + "as-read-at-the-twenty-sixth/" + f); n = 0; left = 0
    for g, o, nw in z:
        if g != f: continue
        if o == skip: left += 1; continue
        assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
    mid = t; m = 0
    for g, o, nw in mine:
        if g != d: continue
        c = t.count(o); assert c == 1, (d, c, o[:60]); t = t.replace(o, nw); m += 1
    new = rd(N + d)
    print("(2) %s: my pairs in: %d (left out: %d); the author's changes: %d; that is %s, character for character: %s" % (f, n, left, m, d, t == new))
    if t != new:
        for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", t), re.split(r"(?<=[.;:]) ", new), lineterm="", n=0): print("      " + l[:500])
    print("    the form as read is that of my twenty-sixth folder, byte for byte: %s" % (rb(N + "as-read-at-the-twenty-sixth/" + f) == rb(R + "twentysixth/" + f)))
print("the ninth here is that of the public source, byte for byte: %s" % (rb(N + "note-long-6.md") == rb("/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-long-6.md")))
