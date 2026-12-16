# Reader, seventeenth look: the list of files to be placed, the public copy as it stands, and what the page's
# sentence on the files, the file about the copy and the tenth addendum name.
# usage: python -I -B rdr17_list.py SEVENTEENTH-FOLDER
import sys, os, re, hashlib
S = sys.argv[1]; P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/"; W = os.path.dirname(os.path.abspath(__file__)) + "/"
R = lambda p: open(p, encoding="utf-8", errors="replace").read(); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
lst = [l for l in R(os.path.join(S, "list/tenth-public-files.txt")).split("\n") if l]
pub = sorted(os.path.relpath(os.path.join(d, f), P) for d, _, fs in os.walk(P) for f in fs)
both = set(lst) & set(pub); after = set(lst) | set(pub)
print("the list: %d files (no doubles: %s); the public copy as it stands: %d files; in both: %d; the copy after the placing: %d files" % (len(lst), len(set(lst)) == len(lst), len(pub), len(both), len(after)))
dry = [l.split("would copy: ")[1].strip() for l in R(os.path.join(S, "list/install-edge-m.dry3.out")).split("\n") if "would copy: " in l]
edge = [r[len("density/edge/"):] for r in dry if r.startswith("density/edge/")]
out = sorted(set(edge) - set(lst)); print("the dry run: %d rows, %d under density/edge; in it and not in the list: %d: %s; in the list and not in it: %d" % (len(dry), len(edge), len(out), out, len(set(lst) - set(edge))))
print("endings in the list that a public page should not get (pickle, npz, state, basis, html, a folder of fetched pages): %s" % [r for r in lst if r.endswith((".pickle", ".npz", ".state", ".basis", ".html", ".htm")) or "/pages/" in r or "records/" in r or "scan" in r])
# the reader's reports and briefs, now and after
print("reports in the public copy now: %s" % [f for f in pub if re.match(r"report-reader[-a-z]*\.md$", f)])
print("reports in the list: %s; briefs in the list: %s" % ([f for f in lst if f.startswith("report-reader")], [f for f in lst if f.startswith("brief-reader")]))
print("briefs in the public copy now: %s" % [f for f in pub if re.match(r"brief-reader[-a-z]*\.md$", f)])
# names in the three texts
def names(t): return sorted(set(re.findall(r"`([^`\s]+\.[A-Za-z0-9.]+)`", t)) | set(re.findall(r"\b(reader-1/work/[\w./-]+\.\w+|long/[\w.-]+\.\w+|rdr\d+[\w.-]*\.\w+|[\w-]+\.(?:md|py|sh|out|json|xz|log))\b", t)))
def where(n):
    cands = [n, "long/" + n, "reader-1/work/" + n]
    for c in cands:
        if c in after: return ("public now" if c in pub else "in the list") + (" (as %s)" % c if c != n else "")
    return None
for label, path in (("the page's sentence on the files", "page-sentences-tenth.txt"), ("the file about the copy", "about-this-copy-g.md"), ("the tenth addendum", "note-tenth-6.md")):
    t = R(os.path.join(S, path))
    if "page-sentences" in path: t = t[t.index("(2) For the fold"):t.index("(3) For the front")]
    ns = [n for n in names(t) if "*" not in n]; missing = [n for n in ns if where(n) is None]
    print("%s: %d names of files; not in the copy after the placing: %d: %s" % (label, len(ns), len(missing), missing))
# the copies said to be the same, byte for byte
a = W + "rdr14/small/small-2-corner-6.json.xz"; b = os.path.join(S, "../fourteenth/long/small-2-corner-6.json.xz"); c = W + "rdr14/floor/small-1.json.xz"; d = P + "long/small-1.json.xz"
print("my copy rdr14/small/small-2-corner-6.json.xz (%d bytes) is the file given to me at the fourteenth look: %s (sha256 %s...; small-6.out of that look has 20f362bb...)" % (os.path.getsize(a), sha(a) == sha(b), sha(a)[:16]))
print("my copy rdr14/floor/small-1.json.xz (%d bytes) is long/small-1.json.xz of the public copy: %s" % (os.path.getsize(c), sha(c) == sha(d)))
print("seed-1.pickle: %d bytes; the four left out add up to %d bytes" % (os.path.getsize(W + "rdr14/floor/seed-1.pickle"), 4481884 + os.path.getsize(a) + os.path.getsize(c) + os.path.getsize(W + "rdr14/floor/seed-1.pickle")))
for n, want in (("long/expand_small_file_c.py", "b2ba5ae3e27f044c1c228feab3f5ba8b2e42642eca6baee52413ec56a41146a9"), ("long/lw_tools.py", "5604930142a0c3f70801a8d85f3d37a4d7b509848e70014ba207beed11fd12b2"), ("long/long_check_b.py", "8427763dea1058257ea21b6ac6113a142777cd6168fa598b0b2339d977ee233e"), ("long/small-2-corner.json.xz", None), ("long/make_small_file_b.py", None), ("long/long_box_test.py", None), ("long/corner_stage.py", None), ("long/expand_box.py", None)):
    p = P + n; print("public now: %-32s %s%s" % (n, "there" if os.path.exists(p) else "NOT THERE", ("; the fingerprint of the one I ran: %s" % (sha(p) == want)) if want and os.path.exists(p) else ""))
# what the tenth names of the addenda that are not in the copy
t = R(os.path.join(S, "note-tenth-6.md"))
for w in ("fourth", "fifth", "sixth", "seventh", "eighth"):
    hits = [t[max(0, m.start() - 70):m.end() + 60].replace("\n", " ") for m in re.finditer(w + r" addendum", t)]
    print("%s addendum: %d time(s) in the tenth" % (w, len(hits)))
    for h in hits: print("      ...%s..." % h)
print("'nine earlier addenda' %d; 'Theorem 9' %d; 'Theorem 8' %d; 'Proposition' %d; 'note-7' %d" % (t.count("nine earlier addenda"), t.count("Theorem 9"), t.count("Theorem 8"), t.count("Proposition"), t.count("note-7")))
