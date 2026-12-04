import json, sys, math
rec = json.load(open(sys.argv[1])); ex = json.load(open(sys.argv[2])); p2 = json.load(open(sys.argv[3]))
W = rec["winters"]
print("layout: top keys", list(rec.keys()), "| main keys", list(rec["main"].keys()), "| north keys", list(rec["north"].keys()))
print("lengths:", len(W), [len(rec[b][k]) for b in ("main", "north") for k in rec[b]], "first, last winter", W[0], W[-1])
print("edge checklists by cell and edge:", p2["edge"])
print("edge checklists with a bird:", p2["edge_has"])
for b in ("main", "north"):
    d = [a - c for a, c in zip(rec[b]["checklists"], p2["not_only_nobird"][b]["checklists"])]
    print(b, "checklists minus those with a row that is not 'nobird' == checklists with a 'nobird' row:", d == ex["nobird_checklists"][b])
print("main nobird share of checklists, per cent:", ["%d:%.2f" % (w, 100 * n / c) for w, n, c in zip(W, ex["nobird_checklists"]["main"], rec["main"]["checklists"])])
S = lambda w: (rec["main"]["redpoll"][W.index(w)] + 0.5) / rec["main"]["checklists"][W.index(w)]
odd = [w for w in range(1989, 2004) if w % 2]
print("line 12: 2020 %.2f; arithmetic mean of the eight %.2f; geometric mean %.2f (per 10,000)" % (
    1e4 * S(2020), 1e4 * sum(S(w) for w in odd) / 8, 1e4 * math.exp(sum(math.log(S(w)) for w in odd) / 8)))
print("line 14 in floating point: 8/10 >= 0.8 is", 8 / 10 >= 0.8)
nut = [(rec["main"]["red-breasted nuthatch"][W.index(w)] + 0.5) / rec["main"]["checklists"][W.index(w)] for w in range(2012, 2024)]
print("nuthatch changes of the log share 2012..2023:", ["%+.4f" % (math.log(b) - math.log(a)) for a, b in zip(nut, nut[1:])])
gro = [(rec["main"]["evening grosbeak"][W.index(w)] + 0.5) / rec["main"]["checklists"][W.index(w)] for w in range(2012, 2024)]
print("grosbeak changes of the log share 2012..2023:", ["%+.4f" % (math.log(b) - math.log(a)) for a, b in zip(gro, gro[1:])])
red = [S(w) for w in range(1989, 2004)]
print("redpoll changes of the log share 1989..2003:", ["%+.3f" % (math.log(b) - math.log(a)) for a, b in zip(red, red[1:])])
print("smallest absolute change of the redpoll log share, 1989-2003: %.3f" % min(abs(math.log(b) - math.log(a)) for a, b in zip(red, red[1:])))
print("main redpoll, VALID 0 rows adding checklists, by winter:", {w: a - c for w, a, c in zip(W, ex["any_valid"]["main"]["redpoll"], rec["main"]["redpoll"]) if a - c})
print("north box checklists: fewest", min(zip(rec["north"]["checklists"], W)), "most", max(zip(rec["north"]["checklists"], W)))
print("main box checklists: fewest", min(zip(rec["main"]["checklists"], W)), "most", max(zip(rec["main"]["checklists"], W)))
tot = sum(f["rows"] for f in ex["files"]); print("rows", tot, "checklists", sum(f["checklists"] for f in ex["files"]))
print("VALID NA rows equal nobird rows in each file:", [f["VALID_values"].get("NA", 0) == f["nobird_rows"] for f in ex["files"]])
print("VALID 0 rows and REVIEWED 1 rows by file:", [(f["file"][8:17], f["VALID_values"].get("0", 0), f["REVIEWED_values"].get("1", 0)) for f in ex["files"]])
print("site-days variant, main redpoll minus letter:", [a - c for a, c in zip(p2["site_days"]["main"]["redpoll"], rec["main"]["redpoll"])])
