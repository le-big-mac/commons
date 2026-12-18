# Reader, twenty-fourth look: (1) the pairs of my twenty-third report as the author saved it against my own checker of that
# look; (2) about-this-copy-o.md against about-this-copy-n.md with my three pairs in; what else differs; (3) the forms n
# against my twenty-third folder; (4) the page's words against the form that my twenty-first pairs give; (5) the Olds of
# this look's pairs, each once, and the words of the clause.
import os, re, collections, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentyfourth/"
rd = lambda p: open(p, encoding="utf-8").read(); rb = lambda p: open(p, "rb").read()
def pairs_of(rep, head):
    body = rep[rep.index(head):]; trip = []; cur = None; old = None
    for l in body.split("\n"):
        m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
        if m: cur = m.group(1); continue
        m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
        if m: old = m.group(1); continue
        m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
        if m: trip.append((cur, old, m.group(1))); old = None
    return trip
trip = pairs_of(rd(N + "report-reader-w.md"), "## Report of the hard reader of the edge addendum, twenty-third look")
src = rd(os.path.join(HERE, "rdr23_old_strings.py")); ns = {"open": open}; exec(src[src.index("SENT = "):src.index("bad = 0")], ns); mine = ns["PAIRS"]
key = {"about": "about-this-copy-n.md", "fourteenth": "note-fourteenth-2.md"}
print("the saved report of the twenty-third look: %d pairs (by file: %s); the same as my checker's %d, Old and New, character for character: %s" % (len(trip), dict(collections.Counter(t[0] for t in trip)), len(mine), sorted(trip) == sorted((key[f], o, n) for f, o, n in mine)))
t = rd(N + "about-this-copy-n.md"); n = 0
for f, o, nw in trip:
    if f == "about-this-copy-n.md": assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
new = rd(N + "about-this-copy-o.md")
print("about-this-copy-o.md is about-this-copy-n.md with my %d pairs in, character for character: %s" % (n, new == t))
if new != t:
    a = re.split(r"(?<=[.;:]) ", t); b = re.split(r"(?<=[.;:]) ", new)
    for l in difflib.unified_diff(a, b, lineterm="", n=0): print("    " + l[:420])
    print("    with every backtick taken out of both, the same: %s" % (new.replace("`", "") == t.replace("`", "")))
print("the form n here is that of my twenty-third folder, byte for byte: %s" % (rb(N + "about-this-copy-n.md") == rb(R + "twentythird/about-this-copy-n.md")))
# (4) the page's words: my twenty-first pairs put into the form of that look, with the twelfth's name changed
p21 = pairs_of(rd(R + "twentysecond/mine-makers/report-reader-u.md"), "## Report of the hard reader of the edge addendum, twenty-first look")
t = rd(R + "twentyfirst/page-sentences-thirteenth.txt"); n = 0
for f, o, nw in p21:
    if f == "page-sentences-thirteenth.txt": assert t.count(o) == 1; t = t.replace(o, nw); n += 1
c = t.count("note-twelfth-2.md"); t = t.replace("note-twelfth-2.md", "note-twelfth-3.md"); page = rd(N + "page-sentences-thirteenth-2.txt")
print("page-sentences-thirteenth-2.txt is the form of my twenty-first look with my %d pairs in and the twelfth's name changed in %d place(s), character for character: %s" % (n, c, page == t))
# (5) this look's pairs
A_old = "; and once for the twelfth, at the thirteenth's look):"
A_new = "; once for the twelfth, at the thirteenth's look; and once for the thirteenth, at a later look whose report is not here yet):"
B_old = "which are made."
B_new = "which are made, but for one that the later look at the thirteenth asked of its closing paragraph (the folder's about-this-copy.md says what is wrong there)."
for nm, o, nw in (("the clause", A_old, A_new), ("which are made", B_old, B_new)):
    print("%s: Old occurs %d time(s) in the page's words; a backtick or a line break in Old or New: %s; words added: %d" % (nm, page.count(o), ("`" in o + nw) or ("\n" in o + nw), len(nw.split()) - len(o.split())))
print("the reader's sentence is in the placed form o: %s; the head of form o has 'the eighth at one' and 'whose report is not in this copy': %s; names of the form in the page's words: note-thirteenth-2.md %d, note-thirteenth-3.md %d, note-fourteenth %d" % ("the list of figures a program made again errs twice" in new, "the eighth at one" in new and "whose report is not in this copy" in new, page.count("note-thirteenth-2.md"), page.count("note-thirteenth-3.md"), page.count("note-fourteenth")))
