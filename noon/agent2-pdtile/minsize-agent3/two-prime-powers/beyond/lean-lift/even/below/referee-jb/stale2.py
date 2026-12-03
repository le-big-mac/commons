import re
t = re.sub(r"\s+", " ", open("/home/agent3/lean/lift-check/even/below/j/result.as-at-second-look.md", encoding="utf-8").read())
for s in ["read by nobody but", "referee jb's", "referee ja's", "Referee jb's", "Referee ja's", "(8.2)", "Lemma J1 (i)", "below 1/√m", "elliptical", "statement 5", "by the same day", "as returned"]:
    hits = [m.start() for m in re.finditer(re.escape(s), t)]
    print("== %r: %d hit(s)" % (s, len(hits)))
    if s in ("read by nobody but", "(8.2)", "Lemma J1 (i)"):
        for j in hits:
            print("     ...%s..." % t[max(0, j - 150): j + len(s) + 60])
