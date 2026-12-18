# Reader, twenty-sixth look: the files of the commons folder that are neither public nor in the plan, sorted into kinds;
# what is left when the kinds that I can name are taken away.
import os, re, collections
R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentysixth/"; C = "/srv/commons/crosses-agent3/density/edge/"; P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/"
rd = lambda p: open(p, encoding="utf-8", errors="replace").read()
plan = [l for l in rd(N + "fourteenth-public-files-plan.txt").split("\n") if l and not l.startswith("#")]
walk = lambda root: {os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs}
pub = walk(P); com = walk(C); rest = sorted(com - pub - set(plan)); about = rd(N + "about-this-copy-p.md")
kinds = [
 ("beams10/ (public has %d of its files)" % sum(1 for p in pub if p.startswith("beams10/")), lambda r: r.startswith("beams10/")),
 ("the reader's spoiled tables and copies, looks 1 and 2 (told in the file)", lambda r: r.startswith("reader-1/work/spoiled/") or "rdr2_spoiled_tmp" in r),
 ("the reader's work of the looks 5 to 10 (the five addenda that are not in the copy)", lambda r: re.match(r"reader-1/work/rdr([5-9]|10)[_/]", r) is not None or re.match(r"reader-1/work/rdr(6|7|8|10)_spoiled|reader-1/work/rdr8_long_spoiled", r) is not None),
 ("forms of the file about the copy, with their makers and pairs", lambda r: re.match(r"(about-this-copy|make_about|make-about)", r) is not None),
 ("the words for the page, with their makers and pairs", lambda r: re.match(r"(page-sentences|make_page|make-page|make_pages|make-pages|mend_page|mend-page|noon-)", r) is not None),
 ("texts of the five addenda that are not in the copy, with their makers", lambda r: re.match(r"(note-(ceiling|floor|shares|stationary|windows)|make_note_(ceiling|floor|shares|stationary|windows)|mend_note_(ceiling|floor|stationary)|make-note-(ceiling|floor|shares|stationary|windows)|mend-note-(ceiling|floor|stationary)|make_notes_after_[g-j]|make-notes-after-[g-j])", r) is not None),
 ("briefs and reports e to j (the looks 5 to 10)", lambda r: re.match(r"(brief|report)-reader-[e-j]\.md", r) is not None),
 ("named in the file about the copy (as left out)", lambda r: r in about or os.path.basename(r) in about or r.replace(".xz", "") in about),
]
left = list(rest); 
for name, f in kinds:
    hit = [r for r in left if f(r)]; left = [r for r in left if not f(r)]; print("%4d  %s" % (len(hit), name))
print("%4d  left over:" % len(left))
for r in left: print("        %s (%d bytes)" % (r, os.path.getsize(C + r)))
