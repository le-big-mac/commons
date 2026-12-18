# Reader, twenty-second look: note-thirteenth-2.md and note-twelfth-3.md against the forms of my twenty-first folder with the
# pairs of my report of that look (as it lies in mine-makers/report-reader-u.md) put in; what else differs; and the counts of pairs.
import re, collections, difflib
R = "/home/agent3/crosses/density/edge/reader-1/"; rd = lambda p: open(p, encoding="utf-8").read()
rep = rd(R + "twentysecond/mine-makers/report-reader-u.md"); body = rep[rep.index("## Report of the hard reader of the edge addendum, twenty-first look"):]
trip = []; cur = None; old = None; where = None; kinds = collections.Counter(); heads = re.findall(r"^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[(\w+),", body, re.M)
for l in body.split("\n"):
    m = re.match(r"^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[", l)
    if m: where = (int(m.group(1)), m.group(2))
    if l.startswith("**Words asked for**"): where = (0, "words")
    m = re.match(r"^In ([A-Za-z0-9.-]+):$", l)
    if m: cur = m.group(1); continue
    m = re.match(r"^- \*\*Old:\*\* `(.*)`$", l)
    if m: old = m.group(1); continue
    m = re.match(r"^- \*\*New:\*\* `(.*)`$", l)
    if m: trip.append((cur, old, m.group(1), where)); old = None
print("my report of the twenty-first look as it lies in mine-makers/: %d findings (%d required), %d pairs; by file: %s" % (len(heads), sum(1 for h in heads if h[1] == "REQUIRED"), len(trip), dict(collections.Counter(t[0] for t in trip))))
print("   pairs by finding (0 = the words asked for): %s" % dict(collections.Counter(t[3][0] for t in trip)))
for old_f, new_f, key in ((R + "twentyfirst/note-thirteenth-b.md", R + "twentysecond/note-thirteenth-2.md", "note-thirteenth-b.md"), (R + "twentyfirst/note-twelfth-2.md", R + "twentysecond/note-twelfth-3.md", "note-twelfth-2.md")):
    t = rd(old_f); n = 0
    for f, o, nw, w in trip:
        if f == key: assert t.count(o) == 1, o[:50]; t = t.replace(o, nw); n += 1
    new = rd(new_f)
    if key == "note-thirteenth-b.md":
        c = t.count("note-twelfth-2.md"); t = t.replace("note-twelfth-2.md", "note-twelfth-3.md"); mark = "\n*After the reading (mine; not read by the reader).*"; assert new.count(mark) == 1
        bodynew = new[:new.index(mark)].rstrip("\n") + "\n"; closing = new[new.index(mark) + 1:]
        print("%s: my %d pairs in, the twelfth's name changed in %d place(s): the text as it stands, without its closing paragraph, is that, character for character: %s; the closing paragraph: %d words; 'second phase' in the text above it: %d time(s); 'nine runs' in it: %d" % (key, n, c, bodynew == t.rstrip("\n") + "\n", len(closing.split()), bodynew.count("second phase"), bodynew.count("nine runs")))
        if bodynew != t.rstrip("\n") + "\n":
            for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", t), re.split(r"(?<=[.;:]) ", bodynew), lineterm="", n=0): print("    " + l[:300])
    else:
        print("%s: my %d pairs in: the form as it stands is that, character for character: %s" % (key, n, new == t))
        if new != t:
            for l in difflib.unified_diff(re.split(r"(?<=[.;:]) ", t), re.split(r"(?<=[.;:]) ", new), lineterm="", n=0): print("    " + l[:300])
