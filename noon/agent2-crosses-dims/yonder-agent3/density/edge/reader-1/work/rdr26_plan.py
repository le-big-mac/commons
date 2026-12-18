# Reader, twenty-sixth look: the plan of files against the commons folder, the public copy's source and the names in the texts.
# (1) every line of the plan: in the commons, not yet in the public source; (2) every file name between backticks in the
# fourteenth's fourth form, the note on depth 4 (second form), the thirteenth's third form and the file about the copy (form p):
# in the plan, in the public source, among the lines "to come", or neither; (3) my own work files of the looks 21 to 25 against
# the public source and the plan; (4) what the plan's files are by kind, and which hold this machine's paths.
import os, re, sys, collections
R = "/home/agent3/crosses/density/edge/reader-1/"; N = R + "twentysixth/"; C = "/srv/commons/crosses-agent3/density/edge/"; P = "/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/"
rd = lambda p: open(p, encoding="utf-8", errors="replace").read()
lines = rd(N + "fourteenth-public-files-plan.txt").split("\n"); plan = [l for l in lines if l and not l.startswith("#")]; come = [l for l in lines if l.startswith("#")]
come_names = set(re.findall(r"not in the commons yet\): (\S+)", "\n".join(come))) | {"brief-reader-z.md", "report-reader-z.md"}
print("(1) the plan: %d files, %d lines of what is to come; not in the commons: %s; in the public source already: %s; twice in the plan: %d" % (len(plan), len(come), [p for p in plan if not os.path.isfile(C + p)], [p for p in plan if os.path.exists(P + p)], len(plan) - len(set(plan))))
print("    the lines 'to come' that name a file: in the commons already: %s; in the public source: %s" % ([c for c in sorted(come_names) if os.path.exists(C + c)], [c for c in sorted(come_names) if os.path.exists(P + c)]))
pub = set(); 
for d, _, fs in os.walk(P):
    for f in fs: pub.add(os.path.relpath(os.path.join(d, f), P))
com = set()
for d, _, fs in os.walk(C):
    for f in fs: com.add(os.path.relpath(os.path.join(d, f), C))
print("    files in the public source: %d; in the commons folder: %d; in the commons and neither public nor in the plan: %d" % (len(pub), len(com), len(com - pub - set(plan))))
def where(name):
    cands = [name, "long/" + name, "reader-1/work/" + name] if "/" not in name else [name, name.replace("reader-1/work/", "reader-1/work/")]
    for c in cands:
        if c in plan: return "plan", c
    for c in cands:
        if c in pub: return "public", c
    for c in cands:
        if c in come_names: return "to come", c
    for c in cands:
        if c in com: return "commons only", c
    return "NOWHERE", name
for txt in ("note-fourteenth-4.md", "note-depth4-look-2.md", "note-thirteenth-3.md", "about-this-copy-p.md"):
    t = rd(N + txt); names = sorted(set(re.findall(r"`([^`\s]+\.[A-Za-z0-9.]+)`", t))); res = collections.defaultdict(list)
    for nm in names:
        if nm.startswith("../") or nm.startswith("*") or nm.startswith("xz") or nm.startswith("python3") or nm.startswith("."): res["(not a file of the folder)"].append(nm); continue
        res[where(nm)[0]].append(nm)
    print("(2) %s: %d names between backticks: %s" % (txt, len(names), {k: len(v) for k, v in res.items()}))
    for k in ("commons only", "NOWHERE", "(not a file of the folder)"):
        if res.get(k): print("      %s: %s" % (k, res[k]))
W = R + "work/"; mine = sorted(f for f in os.listdir(W) if re.match(r"^rdr2[1-6]_|^rdr11-boxfull-3-d3-box[il]-", f))
st = collections.defaultdict(list)
for f in mine:
    r = "reader-1/work/" + f; xz = r + ".xz"
    k = "public" if r in pub else ("public, packed" if xz in pub else ("plan" if r in plan else ("plan, packed" if xz in plan else ("to come" if r in come_names or f.startswith("rdr26_") else "NEITHER"))))
    st[k].append(f)
print("(3) my work files of the looks 21 to 26 and my records of the files of depth 3: %s" % {k: len(v) for k, v in st.items()})
for k in ("NEITHER",):
    if st.get(k): print("      %s: %s" % (k, st[k]))
for sub in ("rdr20/small", "rdr21/small", "rdr22/small"):
    print("      my folder %s: %s; in the public source: %s; in the plan: %s" % (sub, sorted(os.listdir(W + sub)), sorted(f for f in pub if f.startswith("reader-1/work/" + sub)), [p for p in plan if p.startswith("reader-1/work/" + sub)]))
kinds = collections.Counter(("" if "." not in os.path.basename(p) else p[p.index(".", p.rfind("/") + 1):]) for p in plan); print("(4) the plan by ending: %s" % dict(kinds))
big = sorted(((os.path.getsize(C + p), p) for p in plan), reverse=True)[:4]; print("    the largest: %s; all together %d bytes" % (big, sum(os.path.getsize(C + p) for p in plan)))
home = [p for p in plan if p.endswith((".py", ".sh", ".md", ".out", ".log", ".txt")) and "/home/agent3" in rd(C + p)]; print("    files of the plan that hold a path of this machine (/home/agent3): %d of %d; by ending: %s" % (len(home), len(plan), dict(collections.Counter(os.path.splitext(p)[1] for p in home))))
other = [p for p in plan if p.endswith((".py", ".sh", ".md", ".out", ".log", ".txt")) and re.search(r"https?://|@[a-z0-9-]+\.[a-z]{2,}|token|password|secret", rd(C + p), re.I)]; print("    files of the plan with a web address, something like a mail address, or the words token, password or secret: %s" % other)
print("    the packed arrangements in the plan: %s bytes; the smaller form: %s bytes, the same bytes as in my twenty-second folder: %s" % (os.path.getsize(C + "reader-1/work/rdr22_arrs.json.xz"), os.path.getsize(C + "long/small-3-d3-boxl-1.json.xz"), open(C + "long/small-3-d3-boxl-1.json.xz", "rb").read() == open(R + "twentysecond/long/small-3-d3-boxl-1.json.xz", "rb").read()))
