# Reader, twenty-sixth look: the files of the commons folder that are neither in the public copy's source nor in the plan:
# what they are, by first folder and by kind; which of them the texts of the nine addenda, the note and the file about the copy name.
import os, re, collections
R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentysixth/"; C = "/srv/commons/crosses-agent3/density/edge/"; P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/"
rd = lambda p: open(p, encoding="utf-8", errors="replace").read()
plan = [l for l in rd(N + "fourteenth-public-files-plan.txt").split("\n") if l and not l.startswith("#")]
walk = lambda root: {os.path.relpath(os.path.join(d, f), root) for d, _, fs in os.walk(root) for f in fs}
pub = walk(P); com = walk(C); rest = sorted(com - pub - set(plan))
print("in the commons folder %d files; public %d; plan %d; the rest %d; public files that are not in the commons: %d" % (len(com), len(pub), len(plan), len(rest), len(pub - com)))
print("public and not in the commons: %s" % sorted(pub - com)[:12])
top = collections.Counter((r.split("/")[0] if "/" in r else "(the folder itself)") for r in rest); print("the rest by first folder: %s" % top.most_common(12))
two = collections.Counter("/".join(r.split("/")[:3]) for r in rest if r.startswith("reader-1/")); print("   of reader-1: %s" % two.most_common(14))
here = [r for r in rest if "/" not in r]; print("   in the folder itself (%d): %s" % (len(here), here[:80]))
lg = collections.Counter(re.sub(r"[-_.0-9]+", "#", os.path.basename(r))[:22] for r in rest if r.startswith("long/")); print("   of long/ by the shape of the name: %s" % lg.most_common(30))
ext = collections.Counter(os.path.splitext(r)[1] for r in rest); print("the rest by ending: %s" % ext.most_common(12))
