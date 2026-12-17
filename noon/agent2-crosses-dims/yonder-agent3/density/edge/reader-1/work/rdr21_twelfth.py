# Reader, twenty-first look: note-twelfth-2.md against note-twelfth.md of my twentieth folder with my 17 pairs put in
# (the pairs as my checker of that look has them, the fourth's New as my report gave it), and what else differs.
import sys, os, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = "/home/agent3/crosses/density/edge/reader-1/"
old = open(R + "twentieth/note-twelfth.md", encoding="utf-8").read(); new = open(R + "twentyfirst/note-twelfth-2.md", encoding="utf-8").read()
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr20_old_strings.py"), encoding="utf-8").read()
ns = {}; exec(src[src.index("PAIRS = ["):src.index("bad = 0")], ns); PAIRS = ns["PAIRS"]
print("pairs in my checker of the twentieth look: %d" % len(PAIRS))
t = old; inn = 0
for name, o, n in PAIRS:
    if name == "4 digits": n = "the common denominator of the exact duals, which are the sought numbers times 28,991,029,248, has 137 digits, and that of the sought numbers themselves 147"
    assert t.count(o) == 1, name; t = t.replace(o, n); inn += 1
    print("%-16s Old in the new form: %d time(s); New in the new form: %d time(s)" % (name, new.count(o), new.count(n)))
t = t.rstrip("\n") + "\n"
mark = "\n*After the reading (mine; not read by the reader).*"
assert new.count(mark) == 1; body = new[:new.index(mark)].rstrip("\n") + "\n"; closing = new[new.index(mark) + 1:]
print("the twelfth as it stands, without its closing paragraph, is the text of my twentieth folder with my %d pairs in, character for character: %s" % (inn, body == t))
if body != t:
    for l in difflib.unified_diff(t.split("\n"), body.split("\n"), lineterm="", n=0):
        print("   " + l[:400])
print("the closing paragraph: %d characters, %d words, one line: %s" % (len(closing), len(closing.split()), closing.strip().count("\n") == 0))
