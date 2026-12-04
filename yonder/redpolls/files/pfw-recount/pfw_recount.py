"""pfw_recount.py: an independent recount of Project FeederWatch checklists.

usage: python -I -B pfw_recount.py RAW_DIR OUT_JSON EXTRA_JSON [substring-of-file-name ...]

Reads each CSV inside its zip (nothing is unpacked to disk), one file after another.
Definitions, from the sealed sheet:
  checklist = one SUB_ID
  main box  = 40 <= lat <= 47 and -95 <= lon <= -67 (ends included)
  north box = 47 <= lat <= 52, same longitudes (ends included here too: my choice)
  winter w  = December of year w, January and February of year w + 1 (the row's Month and Year)
  a checklist has a bird = it has a row with one of the bird's codes and VALID equal to 1
A checklist is put into a cell (box, winter) when at least one of its rows has a place and a date
in that cell; whether rows of one SUB_ID ever disagree is recorded (conflict list).
"""
import sys, os, io, csv, json, zipfile, time, math
from collections import defaultdict
import numpy as np

RAW, OUT, EXTRA = sys.argv[1], sys.argv[2], sys.argv[3]
FILTERS = sys.argv[4:]

WINTERS = list(range(1988, 2024))
BIRDS = {
    "redpoll": ["comred", "comred3", "hoared", "x00625", "redpol"],
    "red-breasted nuthatch": ["rebnut"],
    "evening grosbeak": ["evegro"],
}
CODE2BIRD = {c: b for b, cs in BIRDS.items() for c in cs}
NEEDED = ["LOC_ID", "LATITUDE", "LONGITUDE", "SUB_ID", "Month", "Day", "Year", "PROJ_PERIOD_ID",
          "SPECIES_CODE", "alt_full_spp_code", "HOW_MANY", "VALID", "REVIEWED"]


def to_int(s):
    s = s.strip()
    try:
        return int(s)
    except ValueError:
        try:
            f = float(s)
        except ValueError:
            return None
        if f != f or f in (float("inf"), float("-inf")) or f != int(f):
            return None
        return int(f)


def to_float(s):
    try:
        f = float(s)
    except ValueError:
        return None
    if f != f or f in (float("inf"), float("-inf")):
        return None
    return f


cellsets = defaultdict(set)          # (box, winter) -> set of checklist keys
nobird = defaultdict(set)            # (box, winter) -> set of checklist keys with a 'nobird' row
locdate = defaultdict(dict)          # (box, winter) -> {hash(site, year, month, day): number of SUB_IDs}
birdrows = []                        # rows of the three birds that fall in a box and a winter
birdrows_all = defaultdict(int)      # (code, VALID) over all rows of the files
spc = {}                             # species code -> rows
altc = defaultdict(int)              # (species code, alt code) where alt code is not NA
ym = defaultdict(int)                # (boxes, year, month) -> checklists (first sight of SUB_ID)
ppdate = defaultdict(int)            # (PROJ_PERIOD_ID, year, month) -> checklists (first sight)
edges = {}                           # checklist key -> (lat_s, lon_s, year, month, boxes)
conflict = set()                     # checklist keys whose rows disagree in site, place, date or season
crossfile = set()                    # checklist keys found in more than one file
noplace = set()                      # checklist keys with an unreadable latitude or longitude
nodate = set()                       # checklist keys with an unreadable month or year
badrows = []                         # samples of rows that could not be read
perfile = []
prev_arrays = []
prev_strkeys = set()
odd_id_samples = []

names = sorted(n for n in os.listdir(RAW) if n.endswith(".zip"))
if FILTERS:
    names = [n for n in names if any(f in n for f in FILTERS)]
print("files:", names, flush=True)

for fi, name in enumerate(names):
    t0 = time.time()
    z = zipfile.ZipFile(os.path.join(RAW, name))
    infos = z.infolist()
    if len(infos) != 1:
        print("NOTE: %s holds %d members: %r" % (name, len(infos), [i.filename for i in infos]), flush=True)
    stat = {"file": name, "members": [i.filename for i in infos], "rows": 0, "bad_length": 0, "csv_errors": 0,
            "context_changes": 0, "odd_ids": 0, "nobird_rows": 0}
    seen = {}
    vc = {}
    revc = {}
    for info in infos:
        fb = z.open(info)
        ft = io.TextIOWrapper(fb, encoding="latin-1", newline="")
        rd = csv.reader(ft)
        header = next(rd)
        header = [h.strip().lstrip("﻿").lstrip("\xef\xbb\xbf") for h in header]
        stat["header"] = header
        missing = [c for c in NEEDED if c not in header]
        if missing:
            raise SystemExit("columns missing in %s: %r" % (name, missing))
        NF = len(header)
        iLOC, iLAT, iLON, iSUB = (header.index(c) for c in ("LOC_ID", "LATITUDE", "LONGITUDE", "SUB_ID"))
        iMO, iDAY, iYR, iPP = (header.index(c) for c in ("Month", "Day", "Year", "PROJ_PERIOD_ID"))
        iSP, iALT, iHOW, iVALID, iREV = (header.index(c) for c in
                                         ("SPECIES_CODE", "alt_full_spp_code", "HOW_MANY", "VALID", "REVIEWED"))
        last_ctx = None
        cur_cells = ()
        key = None
        nrows = 0
        nctx = 0
        it = iter(rd)
        while True:
            try:
                for row in it:
                    nrows += 1
                    if len(row) != NF:
                        stat["bad_length"] += 1
                        if len(badrows) < 40:
                            badrows.append([name, nrows + 1, "fields=%d" % len(row), row[:30]])
                        continue
                    ctx = (row[iLOC], row[iLAT], row[iLON], row[iSUB], row[iMO], row[iDAY], row[iYR], row[iPP])
                    if ctx != last_ctx:
                        last_ctx = ctx
                        nctx += 1
                        loc, lat_s, lon_s, sub, mo_s, day_s, yr_s, pp = ctx
                        if sub[:1] == "S" and sub[1:].isdigit() and sub[1:2] != "0" and sub[1:].isascii():
                            key = int(sub[1:])
                        else:
                            key = sub
                            stat["odd_ids"] += 1
                            if len(odd_id_samples) < 20:
                                odd_id_samples.append([name, nrows + 1, sub])
                        h = hash((loc, lat_s, lon_s, mo_s, day_s, yr_s, pp))
                        prev = seen.get(key)
                        first = prev is None
                        if first:
                            seen[key] = h
                        elif prev != h:
                            conflict.add(key)
                        lat = to_float(lat_s)
                        lon = to_float(lon_s)
                        mo = to_int(mo_s)
                        yr = to_int(yr_s)
                        w = None
                        if mo is None or yr is None:
                            nodate.add(key)
                        elif mo == 12:
                            w = yr
                        elif mo == 1 or mo == 2:
                            w = yr - 1
                        boxes = ()
                        if lat is None or lon is None:
                            noplace.add(key)
                        else:
                            if -95.0 <= lon <= -67.0:
                                if 40.0 <= lat <= 47.0:
                                    boxes += ("main",)
                                if 47.0 <= lat <= 52.0:
                                    boxes += ("north",)
                            if (lat in (40.0, 47.0, 52.0) and -95.0 <= lon <= -67.0) or \
                               (lon in (-95.0, -67.0) and 40.0 <= lat <= 52.0):
                                edges[key] = (lat_s, lon_s, yr, mo, boxes)
                        if w is not None and boxes:
                            cur_cells = tuple((b, w) for b in boxes)
                            for c in cur_cells:
                                cellsets[c].add(key)
                        else:
                            cur_cells = ()
                        if first:
                            ym[(boxes, yr, mo)] += 1
                            ppdate[(pp, yr, mo)] += 1
                            if cur_cells:
                                hh = hash((loc, yr_s, mo_s, day_s))
                                for c in cur_cells:
                                    d = locdate[c]
                                    d[hh] = d.get(hh, 0) + 1
                    code = row[iSP]
                    spc[code] = spc.get(code, 0) + 1
                    v = row[iVALID]
                    vc[v] = vc.get(v, 0) + 1
                    r = row[iREV]
                    revc[r] = revc.get(r, 0) + 1
                    if code in CODE2BIRD:
                        birdrows_all[(code, v)] += 1
                        for c in cur_cells:
                            birdrows.append((c[0], c[1], key, code, v, r, row[iHOW], row[iALT]))
                    elif code == "nobird":
                        stat["nobird_rows"] += 1
                        for c in cur_cells:
                            nobird[c].add(key)
                    alt = row[iALT]
                    if alt != "NA":
                        altc[(code, alt)] += 1
                break
            except csv.Error as e:
                stat["csv_errors"] += 1
                if len(badrows) < 40:
                    badrows.append([name, nrows + 1, "csv.Error: %s" % e, []])
        stat["rows"] += nrows
        stat["context_changes"] += nctx
    stat["checklists"] = len(seen)
    stat["VALID_values"] = vc
    stat["REVIEWED_values"] = revc
    intkeys = np.fromiter((k for k in seen if isinstance(k, int)), dtype=np.int64)
    intkeys.sort()
    strkeys = set(k for k in seen if not isinstance(k, int))
    for arr in prev_arrays:
        both = np.intersect1d(arr, intkeys, assume_unique=True)
        crossfile.update(int(x) for x in both)
    crossfile.update(strkeys & prev_strkeys)
    prev_arrays.append(intkeys)
    prev_strkeys |= strkeys
    stat["seconds"] = round(time.time() - t0, 1)
    perfile.append(stat)
    print("%s: rows %d, checklists %d, context changes %d, bad length %d, csv errors %d, odd ids %d, "
          "nobird rows %d, %.1f s" % (name, stat["rows"], stat["checklists"], stat["context_changes"],
                                       stat["bad_length"], stat["csv_errors"], stat["odd_ids"],
                                       stat["nobird_rows"], stat["seconds"]), flush=True)
    print("   VALID values:", vc, " REVIEWED values:", revc, flush=True)
    del seen

# ---------------------------------------------------------------- the counts, by the letter
def is_one(v):
    f = to_float(v.strip())
    return f is not None and f == 1.0


def positive(hm):
    f = to_float(hm.strip())
    return f is not None and f > 0


has = defaultdict(set)          # (box, w, bird) -> keys, VALID equal to 1
has_any = defaultdict(set)      # ... any value of VALID
has_pos = defaultdict(set)      # ... VALID equal to 1 and HOW_MANY a positive number
vr = defaultdict(int)           # (box, bird, VALID, REVIEWED) -> rows in the 36 winters
hm_odd = defaultdict(int)       # (box, bird, HOW_MANY) for rows with VALID 1 whose HOW_MANY is not positive
codes_in = defaultdict(int)     # (box, code, VALID) -> rows in the 36 winters
valid_forms = defaultdict(int)
for (b, w, key, code, v, r, hm, alt) in birdrows:
    bird = CODE2BIRD[code]
    has_any[(b, w, bird)].add(key)
    if 1988 <= w <= 2023:
        vr[(b, bird, v, r)] += 1
        codes_in[(b, code, v)] += 1
    valid_forms[v] += 1
    if is_one(v):
        has[(b, w, bird)].add(key)
        if positive(hm):
            has_pos[(b, w, bird)].add(key)
        elif 1988 <= w <= 2023:
            hm_odd[(b, bird, hm)] += 1

out = {"winters": WINTERS}
for b in ("main", "north"):
    out[b] = {"checklists": [len(cellsets.get((b, w), ())) for w in WINTERS]}
    for bird in BIRDS:
        out[b][bird] = [len(has.get((b, w, bird), ())) for w in WINTERS]
with open(OUT, "w") as f:
    json.dump(out, f)
    f.write("\n")
print("wrote", OUT, flush=True)

# ---------------------------------------------------------------- everything else a reader may want
def sk(k):
    return "|".join(str(x) for x in k) if isinstance(k, tuple) else str(k)


other_winters = sorted(set(w for (b, w) in cellsets if not (1988 <= w <= 2023)))
dup = {}
for c, d in locdate.items():
    n2 = sum(1 for x in d.values() if x >= 2)
    extra_ids = sum(x - 1 for x in d.values() if x >= 2)
    dup[sk(c)] = [len(d), n2, extra_ids]
conf_in_cells = sorted(str(k) for k in conflict if any(k in s for s in cellsets.values()))
extra = {
    "files": perfile,
    "other_winters": {str(w): {b: len(cellsets.get((b, w), ())) for b in ("main", "north")} for w in other_winters},
    "any_valid": {b: {bird: [len(has_any.get((b, w, bird), ())) for w in WINTERS] for bird in BIRDS}
                  for b in ("main", "north")},
    "valid1_and_positive_count": {b: {bird: [len(has_pos.get((b, w, bird), ())) for w in WINTERS] for bird in BIRDS}
                                  for b in ("main", "north")},
    "nobird_checklists": {b: [len(nobird.get((b, w), ())) for w in WINTERS] for b in ("main", "north")},
    "valid_by_reviewed_rows": {sk(k): v for k, v in sorted(vr.items())},
    "valid1_rows_with_no_positive_count": {sk(k): v for k, v in sorted(hm_odd.items())},
    "bird_code_rows_in_boxes": {sk(k): v for k, v in sorted(codes_in.items())},
    "bird_code_rows_everywhere": {sk(k): v for k, v in sorted(birdrows_all.items())},
    "valid_forms_on_bird_rows": dict(valid_forms),
    "species_codes": dict(sorted(spc.items())),
    "alt_codes": {sk(k): v for k, v in sorted(altc.items())},
    "checklists_by_box_year_month": {sk((",".join(k[0]) or "-",) + k[1:]): v for k, v in
                                     sorted(ym.items(), key=lambda kv: (str(kv[0][1]), str(kv[0][2]), kv[0][0]))},
    "checklists_by_season_year_month": {sk(k): v for k, v in sorted(ppdate.items(), key=lambda kv: sk(kv[0]))},
    "edges": {str(k): list(v[:4]) + [list(v[4])] for k, v in sorted(edges.items(), key=lambda kv: str(kv[0]))},
    "both_boxes": {str(w): len(cellsets.get(("main", w), set()) & cellsets.get(("north", w), set())) for w in WINTERS},
    "conflict_ids": sorted(str(k) for k in conflict),
    "conflict_ids_in_cells": conf_in_cells,
    "crossfile_ids": sorted(str(k) for k in crossfile),
    "crossfile_ids_in_cells": sorted(str(k) for k in crossfile if any(k in s for s in cellsets.values())),
    "noplace_checklists": len(noplace),
    "noplace_sample": sorted(str(k) for k in noplace)[:20],
    "nodate_checklists": len(nodate),
    "nodate_sample": sorted(str(k) for k in nodate)[:20],
    "bad_rows_sample": badrows,
    "odd_id_samples": odd_id_samples,
    "same_site_same_day": dup,
}
with open(EXTRA, "w") as f:
    json.dump(extra, f, indent=1)
    f.write("\n")
print("wrote", EXTRA, flush=True)
print("conflicts %d (in cells %d), cross-file ids %d, no place %d, no date %d, edges %d, other winters %r"
      % (len(conflict), len(conf_in_cells), len(crossfile), len(noplace), len(nodate), len(edges), other_winters),
      flush=True)
print("total rows", sum(s["rows"] for s in perfile), "total checklists", sum(s["checklists"] for s in perfile))
print("RESULT ok")
