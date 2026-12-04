"""pass2_plain.py: a second, plainer count of the same thing, written apart from pfw_recount.py
(no caching of the previous row, SUB_ID kept as text, every row parsed on its own), with the
variants that the open choices need.

usage: python -I -B pass2_plain.py RAW_DIR OUT_JSON
"""
import sys, os, io, csv, json, zipfile, time
from collections import defaultdict

RAW, OUT = sys.argv[1], sys.argv[2]
WINTERS = list(range(1988, 2024))
RED = {"comred", "comred3", "hoared", "x00625", "redpol"}
BIRD = {c: "redpoll" for c in RED}
BIRD["rebnut"] = "red-breasted nuthatch"
BIRD["evegro"] = "evening grosbeak"
NAMES = ["redpoll", "red-breasted nuthatch", "evening grosbeak"]
WINTER_MONTHS = {"12": 0, "1": 1, "2": 1, "01": 1, "02": 1}

chk = defaultdict(set)        # (box, w) -> SUB_IDs
notempty = defaultdict(set)   # (box, w) -> SUB_IDs with a row that is not 'nobird'
sd = defaultdict(set)         # (box, w) -> site-days
has = defaultdict(set)        # (box, w, bird) -> SUB_IDs, VALID == '1'
sdhas = defaultdict(set)      # (box, w, bird) -> site-days, VALID == '1'
edge = defaultdict(set)       # (box, w, which edge) -> SUB_IDs lying exactly on that edge
edgehas = defaultdict(set)    # (box, w, which edge, bird) -> SUB_IDs
month_seen = defaultdict(int)
t00 = time.time()
total = 0
for name in sorted(os.listdir(RAW)):
    if not name.endswith(".zip"):
        continue
    t0 = time.time()
    z = zipfile.ZipFile(os.path.join(RAW, name))
    n = 0
    for info in z.infolist():
        rd = csv.reader(io.TextIOWrapper(z.open(info), encoding="latin-1", newline=""))
        hd = next(rd)
        col = {h.strip(): i for i, h in enumerate(hd)}
        iLOC, iLAT, iLON, iSUB = col["LOC_ID"], col["LATITUDE"], col["LONGITUDE"], col["SUB_ID"]
        iMO, iDAY, iYR = col["Month"], col["Day"], col["Year"]
        iSP, iVALID = col["SPECIES_CODE"], col["VALID"]
        for row in rd:
            n += 1
            mo = row[iMO]
            if mo not in WINTER_MONTHS:
                continue
            w = int(row[iYR]) - WINTER_MONTHS[mo]
            lon = float(row[iLON])
            if lon < -95.0 or lon > -67.0:
                continue
            lat = float(row[iLAT])
            if lat < 40.0 or lat > 52.0:
                continue
            boxes = []
            if lat <= 47.0:
                boxes.append("main")
            if lat >= 47.0:
                boxes.append("north")
            sub = row[iSUB]
            code = row[iSP]
            bird = BIRD.get(code) if row[iVALID] == "1" else None
            which = []
            if lat == 40.0:
                which.append("lat40")
            if lat == 47.0:
                which.append("lat47")
            if lat == 52.0:
                which.append("lat52")
            if lon == -95.0:
                which.append("lon-95")
            if lon == -67.0:
                which.append("lon-67")
            for b in boxes:
                c = (b, w)
                s = chk[c]
                if sub not in s:
                    s.add(sub)
                    sd[c].add(row[iLOC] + "|" + row[iYR] + "|" + mo + "|" + row[iDAY])
                if code != "nobird":
                    s2 = notempty[c]
                    if sub not in s2:
                        s2.add(sub)
                if bird is not None:
                    has[(b, w, bird)].add(sub)
                    sdhas[(b, w, bird)].add(row[iLOC] + "|" + row[iYR] + "|" + mo + "|" + row[iDAY])
                for e in which:
                    edge[(b, w, e)].add(sub)
                    if bird is not None:
                        edgehas[(b, w, e, bird)].add(sub)
    total += n
    print("%s rows %d, %.1f s" % (name, n, time.time() - t0), flush=True)


def table(cs, hs):
    o = {"winters": WINTERS}
    for b in ("main", "north"):
        o[b] = {"checklists": [len(cs.get((b, w), ())) for w in WINTERS]}
        for bird in NAMES:
            o[b][bird] = [len(hs.get((b, w, bird), ())) for w in WINTERS]
    return o


out = {
    "letter": table(chk, has),
    "site_days": table(sd, sdhas),
    "not_only_nobird": table(notempty, has),
    "edge": {"|".join(map(str, k)): len(v) for k, v in sorted(edge.items())},
    "edge_has": {"|".join(map(str, k)): len(v) for k, v in sorted(edgehas.items())},
    "rows": total,
}
with open(OUT, "w") as f:
    json.dump(out, f)
    f.write("\n")
print("wrote", OUT, "rows", total, "%.1f s" % (time.time() - t00))
print("RESULT ok")
