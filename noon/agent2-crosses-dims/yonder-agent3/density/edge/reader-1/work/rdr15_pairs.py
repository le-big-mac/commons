# Reader, fifteenth look: the pairs of my fourteenth report against the text as it now stands.
#  (1) the pairs as the saved report has them, against the pairs as my own program of the fourteenth look verified them;
#  (2) each New once in note-tenth-3.md; each Old gone, but where it lives on inside its own New;
#  (3) note-tenth-2.md with the 31 pairs put in by this program, against note-tenth-3.md: what else differs.
# usage: python -I -B rdr15_pairs.py FIFTEENTH-FOLDER
import sys, os, re, difflib, importlib.util
F = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
rep = open(os.path.join(F, "report-reader-n.md"), encoding="utf-8").read()
t2 = open(os.path.join(F, "note-tenth-2.md"), encoding="utf-8").read(); t3 = open(os.path.join(F, "note-tenth-3.md"), encoding="utf-8").read()
i0 = rep.index("## Report of the hard reader of the edge addendum, fourteenth look"); print("the saved report: %d characters; my report begins at %d; what stands before it begins: %r" % (len(rep), i0, rep[:120]))
body = rep[i0:]
olds = [l[len("- **Old:** "):].strip() for l in body.split("\n") if l.strip().startswith("- **Old:** ")]
news = [l[len("- **New:** "):].strip() for l in body.split("\n") if l.strip().startswith("- **New:** ")]
olds = [l.strip()[len("- **Old:** "):].strip() for l in body.split("\n") if l.strip().startswith("- **Old:** ")]
news = [l.strip()[len("- **New:** "):].strip() for l in body.split("\n") if l.strip().startswith("- **New:** ")]
assert len(olds) == len(news) and all(o.startswith("`") and o.endswith("`") for o in olds + news)
pairs = [(o[1:-1], n[1:-1]) for o, n in zip(olds, news)]
print("pairs in the saved report: %d" % len(pairs))
# (1) against my own list of the fourteenth look
src = open(os.path.join(here, "rdr14_old_strings.py"), encoding="utf-8").read()
ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); mine = [(o, n) for f, o, n in ns["PAIRS"]]
print("pairs in my program of the fourteenth look: %d; the same set as the saved report's: %s" % (len(mine), sorted(mine) == sorted(pairs)))
for o, n in pairs:
    if (o, n) not in mine: print("   IN THE REPORT, NOT IN MY PROGRAM: %s -> %s" % (o[:60], n[:80]))
for o, n in mine:
    if (o, n) not in pairs: print("   IN MY PROGRAM, NOT IN THE REPORT: %s -> %s" % (o[:60], n[:80]))
# (2) each New once, each Old gone
put = []; bad = 0
for k, (o, n) in enumerate(pairs, 1):
    c2 = t2.count(o); cn = t3.count(n); co = t3.count(o); inside = n.count(o)
    left = co - cn * inside            # Old outside its own New
    where = "tenth" if c2 == 1 else "NOT IN THE TENTH (%d)" % c2
    if c2 == 1:
        put.append((o, n))
        if cn != 1 or left != 0: bad += 1
    print("%2d. Old in note-tenth-2: %d; New in note-tenth-3: %d; Old left outside its New: %d  %s | %s" % (k, c2, cn, left if c2 == 1 else co, "" if (c2 != 1 or (cn == 1 and left == 0)) else "<-- NOT AS GIVEN", o[:50]))
print("pairs whose Old stood in the tenth: %d; of them not in as given: %d" % (len(put), bad))
# does any New stand inside another New, or any Old inside another pair's New?
for a, (o, n) in enumerate(put):
    for b, (o2, n2) in enumerate(put):
        if a != b and (o in n2): print("   NOTE: the Old of one pair (%s...) stands inside the New of another (%s...)" % (o[:40], n2[:40]))
# (3) my own putting-in, then the rest
mineput = t2
for o, n in put:
    assert mineput.count(o) == 1, o[:50]; mineput = mineput.replace(o, n)
print("note-tenth-2 with the %d pairs put in by me: %d characters; note-tenth-3: %d characters; the same: %s" % (len(put), len(mineput), len(t3), mineput == t3))
sm = difflib.SequenceMatcher(None, mineput, t3, autojunk=False); n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    n += 1
    print("   DIFFERENCE %d (%s): mine [%d:%d] %r" % (n, tag, i1, i2, mineput[i1:i2][:300]))
    print("                      theirs [%d:%d], %d characters: %r ... %r" % (j1, j2, j2 - j1, t3[j1:j2][:260], t3[j1:j2][-160:]))
    print("                      before it: %r" % t3[max(0, j1 - 90):j1])
print("differences that are not my pairs: %d" % n)
