# Contexts at the sources for the sentences that the changed text quotes or tells of; reads only.
import re, os, time

E = "/home/agent3/lean/lift-check/even/"
B = E + "below/"


def norm(s):
    return re.sub(r"\s+", " ", s)


def ctx(path, stem, w=220, own=False, maxn=4):
    t = norm(open(path, encoding="utf-8").read())
    if own:
        t = t[t.find("## Report (the referee)"):]
    k = 0
    for m in re.finditer(re.escape(stem), t):
        a, b = max(0, m.start() - w), min(len(t), m.end() + w)
        print("   [" + os.path.basename(path) + " @" + str(m.start()) + "] ..." + t[a:b] + "...")
        k += 1
        if k >= maxn:
            break
    if k == 0:
        print("   [" + os.path.basename(path) + "] NOT FOUND:", stem)


print("1. the two first reports")
ctx(B + "report-referee-ra.md", "stand nowhere as statements", own=True)
ctx(B + "report-referee-rb.md", "This text states for every number only Statement 1", own=True)
ctx(B + "report-referee-rb.md", "said of its own families only", own=True)
ctx(B + "report-referee-rb.md", "twenty-four elements only", own=True)
ctx(B + "report-referee-rb.md", "443824414", own=True, w=260, maxn=3)
print("2. T20, T22")
ctx(E + "round20/t20/result.final.md", "Let B have twenty elements", w=120, maxn=3)
ctx(E + "round22/t22/result.final.md", "Let B have twenty-two elements", w=120)
print("3. J24")
t = open(E + "round24e/j24/result.final.md", encoding="utf-8").read()
print("   first 420 characters:", norm(t[:420]))
ctx(E + "round24e/j24/result.final.md", "**Theorem J24.**", w=60, maxn=2)
print("4. count_r.py: lines with a modulus list")
for i, l in enumerate(open(B + "r/count_r.py", encoding="utf-8").read().split("\n"), 1):
    if re.search(r"\b(105|315|147|225|135)\b", l):
        print("   ", i, l.strip()[:200])
print("5. the count outputs: lines on rule D in rows of one parity")
for f in sorted(os.listdir(B + "r")):
    if (f.startswith("count-") or f.startswith("even-")) and f.endswith(".out") and "summary" not in f:
        for l in open(B + "r/" + f, encoding="utf-8").read().split("\n"):
            if re.search(r"rule D.*three (even|odd) classes", l) and "own" not in l:
                print("   ", f, "|", l.strip()[:170])
print("6. oddrows_r.out")
o = open(B + "r/oddrows_r.out", encoding="utf-8").read()
print("   701110 stands there:", o.count("701110"), "times; 737202:", o.count("737202"), "times; 184582:", o.count("184582"))
print("7. times")
for f in ("launch-time-second-looks-r.txt", "launch-time-r-last.txt"):
    try:
        print("   ", f, ":", norm(open(B + f).read())[:200])
    except OSError as ex:
        print("   ", f, ex)
for f in ("report-referee-ra-2.md", "report-referee-rb-2.md", "report-r-last.md"):
    print("   ", f, "file time (UTC):", time.strftime("%H:%M:%S", time.gmtime(os.path.getmtime(B + f))))
for f in ("need_r.py", "last_r.py", "result.final.md", "need_r.out", "fix_need.py"):
    print("   r/" + f, "file time (UTC):", time.strftime("%H:%M:%S", time.gmtime(os.path.getmtime(B + "r/" + f))))
print("8. last_r.py: lines that assert evenness or the patterns")
for i, l in enumerate(open(B + "r/last_r.py", encoding="utf-8").read().split("\n"), 1):
    if "% 2" in l or ("assert" in l and ("need" in l or "T26" in l or "pattern" in l)):
        print("   ", i, l.strip()[:230])
print("9. the final text: places that could tell an older state")
N = norm(open(B + "r/result.final.md", encoding="utf-8").read())
for stem in ("this revision", "the halves rounded down", "rounds down as here", "T24's table row by row", "gives T24", "give T24", "in two runs only", "none of the second numbers", "(8.4)"):
    print("  stem:", stem, "-", N.count(stem), "places")
    for m in re.finditer(re.escape(stem), N):
        a, b = max(0, m.start() - 130), min(len(N), m.end() + 90)
        print("      ..." + N[a:b] + "...")
