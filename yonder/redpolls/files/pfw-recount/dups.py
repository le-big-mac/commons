"""dups.py: what the checklists are that share a site and a day with another SUB_ID (main box, one winter a file).
usage: python -I -B dups.py RAW_DIR  NAMEPART:WINTER [NAMEPART:WINTER ...]"""
import sys, os, io, csv, zipfile
from collections import defaultdict, Counter
RAW = sys.argv[1]
RED = {"comred", "comred3", "hoared", "x00625", "redpol"}
for spec in sys.argv[2:]:
    part, winter = spec.split(":")
    winter = int(winter)
    name = [n for n in sorted(os.listdir(RAW)) if part in n and n.endswith(".zip")][0]
    z = zipfile.ZipFile(os.path.join(RAW, name))
    rd = csv.reader(io.TextIOWrapper(z.open(z.infolist()[0]), encoding="latin-1", newline=""))
    hd = next(rd)
    col = {h.strip(): i for i, h in enumerate(hd)}
    sd = defaultdict(lambda: defaultdict(set))
    meta = {}
    for row in rd:
        mo = row[col["Month"]]
        if mo not in ("12", "1", "2"):
            continue
        w = int(row[col["Year"]]) - (0 if mo == "12" else 1)
        if w != winter:
            continue
        lat = float(row[col["LATITUDE"]]); lon = float(row[col["LONGITUDE"]])
        if not (40.0 <= lat <= 47.0 and -95.0 <= lon <= -67.0):
            continue
        key = (row[col["LOC_ID"]], row[col["Year"]], mo, row[col["Day"]])
        sub = row[col["SUB_ID"]]
        sd[key][sub].add((row[col["SPECIES_CODE"]], row[col["HOW_MANY"]], row[col["VALID"]]))
        meta[sub] = (row[col["Data_Entry_Method"]], row[col["ENTRY_TECHNIQUE"]], row[col["DAY1_AM"]], row[col["DAY1_PM"]],
                     row[col["DAY2_AM"]], row[col["DAY2_PM"]], row[col["EFFORT_HRS_ATLEAST"]])
    multi = {k: v for k, v in sd.items() if len(v) >= 2}
    nsub = sum(len(v) for v in sd.values())
    print("== %s, main box, winter %d: site-days %d, SUB_IDs %d, site-days with 2 or more SUB_IDs %d (extra SUB_IDs %d)"
          % (name, winter, len(sd), nsub, len(multi), sum(len(v) - 1 for v in multi.values())))
    same = sum(1 for v in multi.values() if len(set(frozenset(s) for s in v.values())) == 1)
    samesp = sum(1 for v in multi.values() if len(set(frozenset(c for c, h, x in s) for s in v.values())) == 1)
    allnob = sum(1 for v in multi.values() if all({c for c, h, x in s} == {"nobird"} for s in v.values()))
    somenob = sum(1 for v in multi.values() if any({c for c, h, x in s} == {"nobird"} for s in v.values()))
    print("   all SUB_IDs of the site-day with the same rows (code, count, VALID): %d; with the same codes: %d; "
          "all of them 'nobird' only: %d; at least one of them 'nobird' only: %d" % (same, samesp, allnob, somenob))
    red_sd = sum(1 for v in multi.values() if any(any(c in RED and x == "1" for c, h, x in s) for s in v.values()))
    red_sub = sum(sum(1 for s in v.values() if any(c in RED and x == "1" for c, h, x in s)) for v in multi.values())
    print("   site-days among them with a redpoll: %d; SUB_IDs among them with a redpoll: %d" % (red_sd, red_sub))
    nob_all = sum(1 for v in sd.values() for s in v.values() if {c for c, h, x in s} == {"nobird"})
    nob_mixed = sum(1 for v in sd.values() for s in v.values() if "nobird" in {c for c, h, x in s} and len({c for c, h, x in s}) > 1)
    print("   in the whole cell: SUB_IDs that are 'nobird' only: %d; SUB_IDs with 'nobird' and another code: %d" % (nob_all, nob_mixed))
    print("   months of the doubled site-days:", sorted(Counter((k[1], k[2]) for k in multi).items()))
    print("   entry method of their SUB_IDs:", Counter(meta[s][0] for v in multi.values() for s in v).most_common(8))
    print("   entry method in the whole cell:", Counter(meta[s][0] for v in sd.values() for s in v).most_common(8))
    locs = Counter(k[0] for k in multi)
    print("   sites with doubled days: %d; most days at one site: %s" % (len(locs), locs.most_common(5)))
    i = 0
    for k, v in sorted(multi.items()):
        if i >= 4:
            break
        i += 1
        print("   example", k, {s: (sorted(c for c, h, x in rows)[:6], meta[s]) for s, rows in v.items()})
print("RESULT ok")
