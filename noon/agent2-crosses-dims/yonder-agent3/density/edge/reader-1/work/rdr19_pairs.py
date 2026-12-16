# Reader, nineteenth look: my pairs of the eighteenth look (as my program of that look verified them) and the pair of
# my fourteenth look for the ninth addendum, put into the texts I read, and the results held against the new forms.
# usage: python -I -B rdr19_pairs.py NINETEENTH-FOLDER
import sys, os, re, difflib
N = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__)); R = lambda p: open(p, encoding="utf-8").read()
src = R(os.path.join(here, "rdr18_old_strings.py")); ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); P18 = ns["PAIRS"]
src = R(os.path.join(here, "rdr14_old_strings.py")); ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); P14 = [p for p in ns["PAIRS"] if p[0] == "ninth"]
print("pairs of the eighteenth look: %d (%s); the fourteenth look's pair for the ninth: %d" % (len(P18), {f: sum(1 for p in P18 if p[0] == f) for f in ("eleventh", "tenth", "ninth", "page")}, len(P14)))
files = {"eleventh": ("texts/note-eleventh-2.md", "texts/note-eleventh-3.md"), "tenth": ("texts/note-tenth-6.md", "texts/note-tenth-7.md"), "ninth": ("texts/note-long-4.md", "texts/note-long-5.md"), "page": ("page/page-sentences-tenth-2.txt", "page/page-sentences-tenth-3.txt")}
for f, (a, b) in files.items():
    old = R(os.path.join(N, a)); new = R(os.path.join(N, b)); made = old; n = 0
    for (ff, o, nw) in P18 + P14:
        if ff != f: continue
        c = made.count(o); cn = new.count(nw); left = new.count(o) - cn * nw.count(o); n += 1
        print("   [%s] Old stands %d time(s) in the form I read; New stands %d time(s) in the new form; Old left outside its New: %d | %s" % (f, c, cn, left, o[:56]))
        if c == 1: made = made.replace(o, nw)
    print("%s: %d pairs; %s with them put in is %s: %s" % (f, n, a.split("/")[-1], b.split("/")[-1], made == new))
    if made != new:
        k = 0
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, made, new, autojunk=False).get_opcodes():
            if tag == "equal": continue
            k += 1; print("      difference %d (%s): mine %d characters %r; theirs %d characters: %r ... %r" % (k, tag, i2 - i1, made[i1:i2][:80], j2 - j1, new[j1:j2][:150], new[j1:j2][-110:]))
            print("          before it: %r" % new[max(0, j1 - 70):j1])
