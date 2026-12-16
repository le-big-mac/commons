# Reader, nineteenth look: the page's words for six addenda and the file about the copy, made again from what they
# were made from by their pairs; the names they hold against the public copy and the plan; the renaming.
# usage: python -I -B rdr19_page.py NINETEENTH-FOLDER
import sys, os, re, hashlib
N = sys.argv[1]; P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/"; W = os.path.dirname(os.path.abspath(__file__)) + "/"
R = lambda p: open(p, encoding="utf-8", errors="replace").read(); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
def three(t):
    parts = re.split(r"\n\((\d)\) [^\n]*\n\n", "\n" + t); return {int(parts[i]): parts[i + 1].strip() for i in range(1, len(parts), 2)}
new = three(R(N + "/page/page-sentences-eleventh.txt")); old = three(R(N + "/page/page-sentences-tenth-3.txt")); pairs = R(N + "/page/page-sentences-eleventh.pairs.txt")
blocks = re.findall(r"In \((\d)\), pair (\d+)\n- Old: (.*)\n- New: (.*)\n", pairs); made = dict(old)
for which, n, o, nw in blocks:
    k = int(which); c = made[k].count(o)
    if c != 1 or new[k].count(nw) != 1: print("   (%d) pair %s: Old stands %d time(s), New %d time(s)" % (k, n, c, new[k].count(nw)))
    if c == 1: made[k] = made[k].replace(o, nw)
print("the page's words: %d pairs; the words for five addenda with them put in are the words for six: %s; words: %s" % (len(blocks), {k: made[k] == new[k] for k in (1, 2, 3)}, {k: len(new[k].split()) for k in new}))
noonp = R(N + "/page/noon-paragraph-as-it-stands.txt").strip(); print("Noon's paragraph as it stands: begins %r; has 'worth even one': %s" % (noonp[:14], "whether they are worth even one is not shown" in noonp))
h = R(N + "/page/about-this-copy-h.md"); j = R(N + "/page/about-this-copy-j.md"); ap = R(N + "/page/about-this-copy-j.pairs.txt")
print("about-this-copy-h.md is the file in the public copy now: %s" % (h == R(P + "about-this-copy.md")))
ab = re.findall(r"Pair (\d+)(?: \([^)]*\))?\n- Old: (.*)\n- New: ((?:.*\n)*?)\n", ap); made_j = h
for n, o, nw in ab:
    nw = nw.rstrip("\n"); c = made_j.count(o)
    if c != 1 or j.count(nw) != 1: print("   about, pair %s: Old stands %d time(s) in h; New stands %d time(s) in j" % (n, c, j.count(nw)))
    if c == 1: made_j = made_j.replace(o, nw)
paras = re.findall(r'New paragraphs?, after the paragraph ([^\n]*):\n\n((?:.+\n\n?)+?)(?=New paragraph|\Z)', ap)
print("about: %d pairs, %d places with new paragraphs: %s" % (len(ab), len(paras), [p[0][:60] for p in paras]))
anchors = {0: "which are here.", 1: "The pages that I fetched for its search in print are neither here nor in the shared space."}
for i, (where, body) in enumerate(paras):
    body = body.strip(); end = anchors[i]; idx = [m.end() for m in re.finditer(re.escape(end), made_j)]
    k = idx[-1] if i == 0 else idx[0]; made_j = made_j[:k] + "\n\n" + body + made_j[k:]
print("the form h with the pairs and the new paragraphs put in is the form j: %s" % (made_j == j))
if made_j != j:
    import difflib
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, made_j, j, autojunk=False).get_opcodes():
        if tag != "equal": print("      differs (%s): mine %r theirs %r" % (tag, made_j[i1:i2][:100], j[j1:j2][:100]))
# names
plan = R(N + "/list/eleventh-public-files-plan.txt").split("\n"); lst = [l for l in plan if l and not l.startswith("#")]; tocome = [l for l in plan if l.startswith("#")]
pub = sorted(os.path.relpath(os.path.join(d, f), P) for d, _, fs in os.walk(P) for f in fs); after = set(lst) | set(pub) | {"note-eleventh-4.md", "note-tenth-8.md", "note-long-6.md", "brief-reader-s.md", "report-reader-s.md"}
print("the plan: %d files (no doubles: %s; already public: %d); to come: %d lines; the public copy now: %d files; page-sentences files in it: %s; in the plan: %s" % (len(lst), len(set(lst)) == len(lst), len(set(lst) & set(pub)), len(tocome), len(pub), [f for f in pub if "page-sentences" in f], [f for f in lst if "page-sentences" in f]))
dry = [l.split("would copy: density/edge/")[1].strip() for l in R(N + "/list/install-edge-o.dry.out").split("\n") if "would copy: density/edge/" in l]
print("the dry run: %d files under density/edge; in it and not in the plan: %s" % (len(dry), sorted(set(dry) - set(lst))))
def names(t): return sorted(set(re.findall(r"`([^`\s]+\.[A-Za-z0-9.]+)`", t)) | set(re.findall(r"\b(reader-1/work/[\w./-]+\.\w+|long/[\w.-]+\.\w+)\b", t)))
def where(n): return any(c in after for c in (n, "long/" + n, "reader-1/work/" + n))
for label, t in (("the page's sentence on the files", new[2]), ("the file about the copy", j), ("the eleventh's text", R(N + "/texts/note-eleventh-3.md")), ("the tenth's new closing paragraph", R(N + "/texts/note-tenth-7.md").strip().split("\n")[-1]), ("the ninth's new closing paragraph", R(N + "/texts/note-long-5.md").strip().split("\n")[-1])):
    ns = [n for n in names(t) if "*" not in n]; print("%s: %d names; not in the copy after the placing: %s" % (label, len(ns), [n for n in ns if not where(n)]))
mine = sorted(os.path.relpath(os.path.join(d, f), W) for d, _, fs in os.walk(W) for f in fs); m18 = [f for f in mine if f.startswith("rdr18") or "boxfull-3-d3-cmom-18" in f or "boxfull-3-lift3" in f]
pl = {l[len("reader-1/work/"):] for l in lst if l.startswith("reader-1/work/")}
print("my files of the eighteenth look in work/: %d; in the plan: %d of the plan's %d of mine; in work/ and not in the plan: %s; in the plan and not in work/: %s" % (len(m18), sum(1 for f in m18 if f in pl), len(pl), [f for f in m18 if f not in pl], sorted(pl - set(mine))))
print("in the public copy now: my files of the seventeenth look: %d; my record rdr11-boxfull-3-d3-cmom-12.poly.json: %s" % (sum(1 for f in pub if "/rdr17" in f), "reader-1/work/rdr11-boxfull-3-d3-cmom-12.poly.json" in pub))
a = W + "rdr18/small/small-3-d3-cmom-18.json.xz"; b = N + "/../eighteenth/long/small-3-d3-cmom-18.json.xz"; print("my copy of the smaller form is the file given to me at the eighteenth look: %s (%d bytes, sha256 %s...; small-d3-cmom-18.out has 6fd571c8...)" % (sha(a) == sha(b), os.path.getsize(a), sha(a)[:16]))
# the renaming
for f in ("note-eleventh-3.md", "note-tenth-7.md", "note-long-5.md"):
    t = R(N + "/texts/" + f); body = t.strip().split("\n"); last = body[-1]
    print("%s: note-tenth-6.md %d time(s) (in its last paragraph %d); note-long-4.md %d (last %d); note-eleventh-3.md %d (last %d); note-tenth-7.md %d; note-long-5.md %d; note-eleventh-2.md %d" % (f, t.count("note-tenth-6.md"), last.count("note-tenth-6.md"), t.count("note-long-4.md"), last.count("note-long-4.md"), t.count("note-eleventh-3.md"), last.count("note-eleventh-3.md"), t.count("note-tenth-7.md"), t.count("note-long-5.md"), t.count("note-eleventh-2.md")))
t = R(N + "/texts/note-eleventh-3.md")
for w in ("fourth", "fifth", "sixth", "seventh", "eighth"): print("the eleventh names the %s addendum %d time(s)" % (w, len(re.findall(w + r" addendum", t))))
print("earlier forms of the eleventh with the wrong sentence: note-eleventh-2.md %d; the first form (mine-makers) %d" % (R(N + "/texts/note-eleventh-2.md").count("more than a seventh of its cells and 1"), R(N + "/../eighteenth/mine-makers/note-eleventh.md").count("more than a seventh of its cells and 1")))
