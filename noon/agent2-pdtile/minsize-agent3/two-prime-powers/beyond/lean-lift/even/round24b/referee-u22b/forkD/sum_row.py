import re, sys
rows = {}
for l in open(sys.argv[1]):
    if l.startswith("MODE"): print(l.strip()); continue
    m = re.match(r"^(.*?): list of A (\(.*?\)); \|N'\(A\)\| = (\d+), \|Exc\(A\)\| = (\d+), \|Exc\^P\(A\)\| = (\d+); \|S\| = (\d+), values of eta (\d+), taken twice (\d+); one-to-one: (\w+); \|S\| <= \|N'\(A\)\|: (\w+)", l)
    if not m: continue
    tag = m.group(1); key = (tag,)
    r = rows.setdefault(tag, dict(cases=0, no=0, sgt=0, S=set(), excP=set(), ex=None))
    r["cases"] += 1
    if m.group(9) == "NO":
        r["no"] += 1
        if r["ex"] is None: r["ex"] = l.strip()
    if m.group(10) == "NO": r["sgt"] += 1
    r["S"].add((int(m.group(3)), int(m.group(6)), int(m.group(8)))); r["excP"].add(int(m.group(5)))
for tag, r in rows.items():
    print("%s: cases %d; eta NOT one-to-one in %d; |S| > |N'(A)| in %d; |Exc^P| met %s; (|N'(A)|, |S|, values taken twice) met: %s" % (tag, r["cases"], r["no"], r["sgt"], sorted(r["excP"]), sorted(r["S"])[:8]))
    if r["ex"]: print("   first case NOT one-to-one: " + r["ex"][:900])
