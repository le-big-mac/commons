# Reader, sixteenth look: (1) my fifteen pairs of the fifteenth look in the fourth form; (2) what differs between
# the fourth and the fifth form; (3) the record of the search: what was added to the form I read.
# usage: python -I -B rdr16_changes.py SIXTEENTH-FOLDER FIFTEENTH-FOLDER
import sys, os, re, difflib
S, F = sys.argv[1], sys.argv[2]; R = lambda p: open(p, encoding="utf-8").read()
t3 = R(os.path.join(F, "note-tenth-3.md")); t4 = R(os.path.join(S, "note-tenth-4.md")); t5 = R(os.path.join(S, "note-tenth-5.md"))
rep = R(os.path.join(S, "report-reader-o.md")); body = rep[rep.index("## Report of the hard reader of the edge addendum, fifteenth look"):]
olds = [l.strip()[len("- **Old:** "):].strip()[1:-1] for l in body.split("\n") if l.strip().startswith("- **Old:** ")]
news = [l.strip()[len("- **New:** "):].strip()[1:-1] for l in body.split("\n") if l.strip().startswith("- **New:** ")]
print("pairs in the saved report of the fifteenth look: %d" % len(olds))
rec3 = R(os.path.join(F, "long/search-in-print-tenth.md")); rec4 = R(os.path.join(S, "long/search-in-print-tenth.as-read-at-the-fifteenth-look.md")); rec5 = R(os.path.join(S, "long/search-in-print-tenth.md"))
mine = t3; minerec = rec3; bad = 0
for k, (o, n) in enumerate(zip(olds, news), 1):
    a, b = t3.count(o), rec3.count(o)
    if a == 1: mine = mine.replace(o, n); c = t4.count(n); left = t4.count(o) - c * n.count(o); where = "text"
    elif b == 1: minerec = minerec.replace(o, n); c = rec4.count(n); left = rec4.count(o) - c * n.count(o); where = "record"
    else: c = left = -1; where = "NOWHERE"
    if c != 1 or left != 0: bad += 1
    print("%2d. [%s] New stands %d time(s) in the fourth form; Old left outside its New: %d | %s" % (k, where, c, left, o[:60]))
print("pairs not in as given: %d" % bad)
a = "- That K could be small: nothing was done to make the numbers simple. Nothing was searched in print for the statement of this addendum:"
if mine.count(a) == 1: mine = mine.replace(a, "- That K could be small: nothing was done to make the numbers simple.\n- In print: nothing was searched for the statement of this addendum:")
print("the third form with my 14 pairs and the new item put in by me is the fourth form: %s; the record with my pair is the record as I am said to have read it: %s" % (mine == t4, minerec == rec4))
def show(a, b, name):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); n = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": continue
        n += 1; print("   %s, difference %d (%s): was %d characters: %r ... %r" % (name, n, tag, i2 - i1, a[i1:i2][:150], a[i1:i2][-90:]))
        print("        now %d characters: %r ... %r" % (j2 - j1, b[j1:j2][:150], b[j1:j2][-90:]))
        print("        before it: %r" % b[max(0, j1 - 80):j1])
    return n
# the fourth against the fifth, by sentences so that the differences come out whole
def pieces(t): return re.split(r"(?<=[.:;)]) ", t)
p4, p5 = pieces(t4), pieces(t5); sm = difflib.SequenceMatcher(None, p4, p5, autojunk=False); n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal": continue
    n += 1; was = " ".join(p4[i1:i2]); now = " ".join(p5[j1:j2])
    print("FOURTH -> FIFTH, place %d (%s): was (%d words) %r ... %r" % (n, tag, len(was.split()), was[:160], was[-120:]))
    print("      now (%d words) %r ... %r" % (len(now.split()), now[:160], now[-120:]))
print("places where the fifth form differs from the fourth: %d" % n)
print("the record of the search: the form I read is a beginning of the new form: %s; added: %d characters, %d words" % (rec5.startswith(rec4.rstrip("\n")), len(rec5) - len(rec4), len(rec5[len(rec4.rstrip(chr(10))):].split())))
