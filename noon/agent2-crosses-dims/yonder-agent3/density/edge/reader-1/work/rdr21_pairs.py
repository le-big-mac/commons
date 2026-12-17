# Reader, twenty-first look: (1) the words on the page now (page-sentences-eleventh-2.txt) and the about-file's form k against
# the forms of my nineteenth look with my pairs of that look put in, and form k against the public copy's about-this-copy.md;
# (2) the author's 11 + 11 pairs: each Old exactly once in the old form, and the old form with the pairs in is the new form,
# character for character (a pilcrow in a New stands for a new line).
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentyfirst/"
rd = lambda p: open(p, encoding="utf-8").read()
src = rd(os.path.join(HERE, "rdr19_old_strings.py")); ns = {"open": open}
exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); P19 = ns["PAIRS"]
for key, oldf, newf in (("page", R + "nineteenth/page/page-sentences-eleventh.txt", N + "page-sentences-eleventh-2.txt"), ("about", R + "nineteenth/page/about-this-copy-j.md", N + "about-this-copy-k.md")):
    t = rd(oldf); n = 0
    for f, o, nw in P19:
        if f == key: assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
    print("%s: the form of my nineteenth look with my %d pairs of that look in is %s, character for character: %s" % (key, n, os.path.basename(newf), t == rd(newf)))
    if t != rd(newf):
        import difflib
        a = re.split(r"(?<=[.;:]) ", t); b = re.split(r"(?<=[.;:]) ", rd(newf))
        for l in difflib.unified_diff(a, b, lineterm="", n=0): print("    " + l[:300])
pub = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md"
print("about-this-copy-k.md is the public copy's about-this-copy.md, byte for byte: %s" % (open(N + "about-this-copy-k.md", "rb").read() == open(pub, "rb").read()))
def pairs(path):
    t = rd(path); olds = re.findall(r"^- \*\*Old:\*\* `(.*)`$", t, re.M); news = re.findall(r"^- \*\*New:\*\* `(.*)`$", t, re.M); assert len(olds) == len(news); return list(zip(olds, news))
for pf, oldf, newf in ((N + "page-sentences-thirteenth.pairs.txt", N + "page-sentences-eleventh-2.txt", N + "page-sentences-thirteenth.txt"), (N + "about-this-copy-m.pairs.txt", N + "about-this-copy-k.md", N + "about-this-copy-m.md")):
    ps = pairs(pf); t = rd(oldf); bad = 0
    for o, nw in ps:
        c = t.count(o); bad += (c != 1)
        if c == 1: t = t.replace(o, nw.replace(" ¶ ", "\n"))
    print("%s: %d pairs; Olds not exactly once in the old form: %d; the old form with the pairs in is the new form, character for character: %s" % (os.path.basename(pf), len(ps), bad, t == rd(newf)))
    if t != rd(newf):
        import difflib
        for l in difflib.unified_diff(t.split("\n"), rd(newf).split("\n"), lineterm="", n=0): print("    " + l[:300])
