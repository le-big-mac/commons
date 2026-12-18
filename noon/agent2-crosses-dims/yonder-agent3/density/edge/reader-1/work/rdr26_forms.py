# Reader, twenty-sixth look: the forms against my pairs.  (1) note-depth4-look-2.md against note-depth4-look.md with the 10
# pairs of my twenty-fifth report (as saved) in; (2) note-fourteenth-4.md against note-fourteenth-3.md with my one pair in;
# (3) note-fourteenth-3.md against note-fourteenth-2.md of my twenty-third folder with my 2 pairs of that look in; (4) the
# saved reports against my own checkers; (5) page-sentences-thirteenth-3.txt against the form before with my 2 pairs of the
# twenty-fourth look; (6) the author's 15 and 12 pairs: Olds once, and the old forms with them in are the new forms.
import os, re, sys, collections, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentysixth/"
rd = lambda p: open(p, encoding="utf-8").read(); rb = lambda p: open(p, "rb").read()
def pairs_of(path, head=None):
    rep = rd(path); body = rep[rep.index(head):] if head else rep; trip = []; cur = None; old = None
    for l in body.split("\n"):
        m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
        if m: cur = m.group(1); continue
        m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
        if m: old = m.group(1); continue
        m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
        if m: trip.append((cur, old, m.group(1))); old = None
    return trip
def show(a, b):
    for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", a), re.split(r"(?<=[.;:]) ", b), lineterm="", n=0): print("      " + l[:500])
y = pairs_of(N + "reports/report-reader-y.md", "## Report of the hard reader of the edge addendum, twenty-fifth look")
print("my twenty-fifth report as saved: %d pairs, by file: %s" % (len(y), dict(collections.Counter(t[0] for t in y))))
src = rd(os.path.join(HERE, "rdr25_old_strings.py")); ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns)
key = {"note": "note-depth4-look.md", "fourteenth": "note-fourteenth-3.md"}
print("   the same pairs as in my checker of that look, Old and New: %s" % (sorted(y) == sorted((key[f], o, n) for f, o, n in ns["PAIRS"])))
t = rd(N + "note-depth4-look.md"); n = 0
for f, o, nw in y:
    if f == "note-depth4-look.md": assert t.count(o) == 1; t = t.replace(o, nw); n += 1
new = rd(N + "note-depth4-look-2.md"); pa = t.rstrip("\n").split("\n\n"); pb = new.rstrip("\n").split("\n\n")
print("(1) note-depth4-look-2.md is the first form with my %d pairs in, character for character: %s; paragraphs %d and %d; the same but for what follows the first form's last paragraph: %s" % (n, new == t, len(pa), len(pb), pb[:len(pa)] == pa))
if new != t and pb[:len(pa)] == pa:
    for extra in pb[len(pa):]: print("      added paragraph (%d words): %s" % (len(extra.split()), extra[:1500]))
elif new != t: show(t, new)
t = rd(N + "note-fourteenth-3.md"); o, nw = [(o, nw) for f, o, nw in y if f == "note-fourteenth-3.md"][0]; t1 = t.replace(o, nw); t2 = t.replace(o, nw.replace("(note-depth4-look.md)", "(`note-depth4-look-2.md`)"))
new = rd(N + "note-fourteenth-4.md"); pa = t2.rstrip("\n").split("\n\n"); pb = new.rstrip("\n").split("\n\n")
print("(2) note-fourteenth-4.md, without its last paragraph, is the third form with my pair in and the name changed: %s (with my pair as I gave it: %s); its last paragraph begins: %s" % (pb[:-1] == pa, new.rstrip("\n").split("\n\n")[:-1] == t1.rstrip("\n").split("\n\n"), pb[-1][:70]))
w = pairs_of(N + "reports/report-reader-w.md", "## Report of the hard reader of the edge addendum, twenty-third look")
t = rd(R + "twentythird/note-fourteenth-2.md"); n = 0
for f, o, nw in w:
    if f == "note-fourteenth-2.md": assert t.count(o) == 1; t = t.replace(o, nw); n += 1
print("(3) note-fourteenth-3.md is note-fourteenth-2.md of my twenty-third folder with my %d pairs of that look in, character for character: %s" % (n, rd(N + "note-fourteenth-3.md") == t))
if rd(N + "note-fourteenth-3.md") != t: show(t, rd(N + "note-fourteenth-3.md"))
for nm, folder in (("report-reader-v.md", "twentythird"), ("report-reader-w.md", "twentyfourth")):
    print("(4) %s here is that of my %s folder, byte for byte: %s" % (nm, folder, rb(N + "reports/" + nm) == rb(R + folder + "/" + nm)))
x = pairs_of(N + "reports/report-reader-x.md", "## Report of the hard reader of the edge addendum, twenty-fourth look")
t = rd(R + "twentyfourth/page-sentences-thirteenth-2.txt"); n = 0
for f, o, nw in x:
    assert t.count(o) == 1; t = t.replace(o, nw); n += 1
print("(5) page-sentences-thirteenth-3.txt is the form of my twenty-fourth folder with my %d pairs of that look in: %s; about-this-copy-o.md is that of my twenty-fourth folder, byte for byte: %s" % (n, rd(N + "page-sentences-thirteenth-3.txt") == t, rb(N + "about-this-copy-o.md") == rb(R + "twentyfourth/about-this-copy-o.md")))
if rd(N + "page-sentences-thirteenth-3.txt") != t: show(t, rd(N + "page-sentences-thirteenth-3.txt"))
for pf, oldf, newf in (("page-sentences-fourteenth-b.pairs.txt", "page-sentences-thirteenth-3.txt", "page-sentences-fourteenth-b.txt"), ("about-this-copy-p.pairs.txt", "about-this-copy-o.md", "about-this-copy-p.md")):
    ps = pairs_of(N + pf); ps2 = re.findall(r"^- \*\*Old:\*\* `(.*)`$", rd(N + pf), re.M); t = rd(N + oldf); bad = 0
    news = re.findall(r"^- \*\*New:\*\* `(.*)`$", rd(N + pf), re.M)
    for o, nw in zip(ps2, news):
        c = t.count(o); bad += (c != 1)
        if c == 1: t = t.replace(o, nw.replace(" ¶ ", "\n"))
    print("(6) %s: %d pairs; Olds not exactly once in the old form: %d; the old form with the pairs in is the new form, character for character: %s" % (pf, len(ps2), bad, t == rd(N + newf)))
    if t != rd(N + newf): show(t, rd(N + newf))
