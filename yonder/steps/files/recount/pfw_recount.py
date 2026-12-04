# A recount of seven birds by winter from the seven FeederWatch zip files.
# Reads each CSV inside its zip (nothing is unpacked to disk).  Writes counts only:
# no site's or checklist's identifier and no coordinate goes into any output.
#
# usage: python -I -B pfw_recount.py RAW_DIR OUT_DIR [ROW_LIMIT_PER_FILE]
import csv
import io
import json
import sys
import time
import zipfile
from collections import Counter

RAW = sys.argv[1]
OUT = sys.argv[2]
LIMIT = int(sys.argv[3]) if len(sys.argv) > 3 else 0
SUFFIX = ".test" if LIMIT else ""

FILES = [
    "PFW_all_1988_1995_May2024_Public.csv.zip",
    "PFW_all_1996_2000_May2024_Public.csv.zip",
    "PFW_all_2001_2005_May2024_Public.csv.zip",
    "PFW_all_2006_2010_May2024_Public.csv.zip",
    "PFW_all_2011_2015_May2024_Public.csv.zip",
    "PFW_all_2016_2020_May2024_Public.csv.zip",
    "PFW_all_2021_2024_May2024_Public.csv.zip",
]
WINTERS = list(range(1988, 2024))
NW = len(WINTERS)
BIRDS = [
    ("northern cardinal", ("norcar", "norcar1")),
    ("red-bellied woodpecker", ("rebwoo",)),
    ("white-breasted nuthatch", ("whbnut", "whbnut2")),
    ("purple finch", ("purfin", "purfin1", "purfin2")),
    ("blue jay", ("blujay",)),
    ("pine grosbeak", ("pingro",)),
    ("pine siskin", ("pinsis",)),
]
BASES = ("norcar", "rebwoo", "whbnut", "purfin", "blujay", "pingro", "pinsis")
NEED = ["LOC_ID", "LATITUDE", "LONGITUDE", "SUB_ID", "Month", "Year",
        "SPECIES_CODE", "alt_full_spp_code", "HOW_MANY", "VALID"]

# bits of the per-checklist code
#  0-5  winter index + 1 (0: no winter of 1988..2023)
#  6    in the box        7  on an end of the box      8  has a row with VALID == '1'
#  9    rows disagree on latitude/longitude/month/year (first row decides)
#  10-12 index of the file of first sight   13  seen again in a later file
#  14-29 sixteen bits of a hash of (latitude, longitude, month, year) as text
#  30+  one bit for each combination (species code, alt code, VALID, HOW_MANY class)
#       that names one of the seven birds
B_IN, B_EDGE, B_HASV, B_INCONS, B_LATER = 64, 128, 256, 512, 8192
SIGMASK = 0xFFFF

checklists = {}          # key of SUB_ID -> code (in memory only, never written)
combos = {}              # (sp, alt, valid, hmclass) -> bit number
tally = Counter()        # (sp, alt, valid) -> rows, over rows of checklists of box and winter
valid_all = Counter()    # VALID -> rows, all rows
touch = {}
hmc = {}
wcache = {}
incons_tally = Counter()
stats = Counter()


def touches(s):
    s = s.lower()
    for b in BASES:
        if b in s:
            return True
    return False


def hmclass(s):
    try:
        x = float(s)
    except ValueError:
        return s
    return "pos" if x > 0 else s


def winter_index(mo, yr):
    try:
        m = int(mo)
        y = int(yr)
    except ValueError:
        stats["month or year not a whole number (rows of first sight)"] += 1
        return 0
    if m == 12:
        w = y
    elif m == 1 or m == 2:
        w = y - 1
    else:
        return 0
    if 1988 <= w <= 2023:
        return w - 1988 + 1
    return 0


def box_bits(lat, lon):
    try:
        la = float(lat)
        lo = float(lon)
    except ValueError:
        stats["latitude or longitude not a number (checklists)"] += 1
        return 0
    if 40.0 <= la <= 47.0 and -95.0 <= lo <= -67.0:
        if la == 40.0 or la == 47.0 or lo == -95.0 or lo == -67.0:
            return B_IN | B_EDGE
        return B_IN
    return 0


t_start = time.time()
per_file = []
for fi, fn in enumerate(FILES):
    t0 = time.time()
    nrows = 0
    nbad = 0
    nbw = 0
    with zipfile.ZipFile(RAW + "/" + fn) as zf:
        infos = zf.infolist()
        if len(infos) != 1:
            raise SystemExit("more than one member in " + fn)
        with zf.open(infos[0]) as raw:
            txt = io.TextIOWrapper(raw, encoding="latin-1", newline="")
            rd = csv.reader(txt)
            header = next(rd)
            ncol = len(header)
            ix = {h: header.index(h) for h in NEED}
            i_lat, i_lon, i_sub = ix["LATITUDE"], ix["LONGITUDE"], ix["SUB_ID"]
            i_mo, i_yr = ix["Month"], ix["Year"]
            i_sp, i_alt, i_hm, i_v = ix["SPECIES_CODE"], ix["alt_full_spp_code"], ix["HOW_MANY"], ix["VALID"]
            get = checklists.get
            for row in rd:
                nrows += 1
                if len(row) != ncol:
                    nbad += 1
                    continue
                sub = row[i_sub]
                rest = sub[1:]
                if sub[:1] == "S" and rest.isdigit() and rest[0] != "0":
                    key = int(rest)
                else:
                    key = sub
                    stats["rows whose SUB_ID is not S and digits"] += 1
                lat = row[i_lat]
                lon = row[i_lon]
                mo = row[i_mo]
                yr = row[i_yr]
                sig = hash((lat, lon, mo, yr)) & SIGMASK
                code = get(key)
                if code is None:
                    my = (mo, yr)
                    wi = wcache.get(my)
                    if wi is None:
                        wi = wcache[my] = winter_index(mo, yr)
                    code = wi | box_bits(lat, lon) | (fi << 10) | (sig << 14)
                    new = code
                    checklists[key] = code
                else:
                    new = code
                    if ((code >> 14) & SIGMASK) != sig:
                        new |= B_INCONS
                        first_bw = (code & 127) > 64
                        row_bw = winter_index(mo, yr) > 0 and (box_bits(lat, lon) & B_IN) > 0
                        incons_tally[(first_bw, row_bw)] += 1
                    if ((code >> 10) & 7) != fi:
                        new |= B_LATER
                v = row[i_v]
                valid_all[v] += 1
                if (code & 127) > 64:
                    nbw += 1
                    sp = row[i_sp]
                    alt = row[i_alt]
                    tally[(sp, alt, v)] += 1
                    if v == "1":
                        new |= B_HASV
                    t = touch.get(sp)
                    if t is None:
                        t = touch[sp] = touches(sp)
                    if not t:
                        t = touch.get(alt)
                        if t is None:
                            t = touch[alt] = touches(alt)
                    if t:
                        hm = row[i_hm]
                        h = hmc.get(hm)
                        if h is None:
                            h = hmc[hm] = hmclass(hm)
                        cb = (sp, alt, v, h)
                        bit = combos.get(cb)
                        if bit is None:
                            bit = combos[cb] = len(combos)
                        new |= 1 << (30 + bit)
                if new != code:
                    checklists[key] = new
                if LIMIT and nrows >= LIMIT:
                    break
    dt = time.time() - t0
    per_file.append({"file": fn, "rows": nrows, "rows of another length": nbad,
                     "rows of checklists of box and winter": nbw, "seconds": round(dt, 1),
                     "distinct checklists so far": len(checklists)})
    print(per_file[-1], flush=True)

# ---- aggregate (counts only) ----
combo_list = [None] * len(combos)
for cb, bit in combos.items():
    combo_list[bit] = cb

main_mask = []
for name, codes in BIRDS:
    m = 0
    for bit, (sp, alt, v, h) in enumerate(combo_list):
        if sp in codes and v == "1":
            m |= 1 << bit
    main_mask.append(m)

n_check = [0] * NW
n_with = [[0] * NW for _ in BIRDS]
agg = Counter()
n_all = 0
n_incons = 0
n_incons_bw = 0
n_later = 0
n_later_bw = 0
n_box_any_month = 0
for code in checklists.values():
    n_all += 1
    if code & B_INCONS:
        n_incons += 1
    if code & B_LATER:
        n_later += 1
    if code & B_IN:
        n_box_any_month += 1
    if (code & 127) > 64:
        wi = (code & 63) - 1
        n_check[wi] += 1
        mask = code >> 30
        for b in range(len(BIRDS)):
            if mask & main_mask[b]:
                n_with[b][wi] += 1
        e = 1 if code & B_EDGE else 0
        hv = 1 if code & B_HASV else 0
        ic = 1 if code & B_INCONS else 0
        lt = 1 if code & B_LATER else 0
        if ic:
            n_incons_bw += 1
        if lt:
            n_later_bw += 1
        agg[(wi, e, hv, ic, lt, mask)] += 1

out = {"winters": WINTERS, "checklists": n_check,
       "with": {name: n_with[b] for b, (name, codes) in enumerate(BIRDS)}}
with open(OUT + "/recount.json" + SUFFIX, "w") as f:
    json.dump(out, f)
    f.write("\n")

side = {
    "combos": [list(cb) for cb in combo_list],
    "records": [[wi, e, hv, ic, lt, str(mask), n] for (wi, e, hv, ic, lt, mask), n in sorted(agg.items())],
    "record fields": ["winter index", "on an end of the box", "has a VALID=1 row",
                      "rows disagree", "seen again in a later file", "combo mask (decimal text)", "checklists"],
    "per file": per_file,
    "distinct checklists, all": n_all,
    "checklists in the box, any month": n_box_any_month,
    "checklists whose rows disagree (all / box and winter)": [n_incons, n_incons_bw],
    "rows that disagree with first row, by (first row in box and winter, this row in box and winter)":
        [[str(k), n] for k, n in sorted(incons_tally.items())],
    "checklists seen again in a later file (all / box and winter)": [n_later, n_later_bw],
    "VALID values over all rows": dict(valid_all),
    "other counters": dict(stats),
    "tally of rows of box and winter by (species code, alt code, VALID)":
        [[sp, alt, v, n] for (sp, alt, v), n in sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))],
}
with open(OUT + "/side.json" + SUFFIX, "w") as f:
    json.dump(side, f)
    f.write("\n")

print("distinct checklists, all:", n_all)
print("checklists of box and winter:", sum(n_check))
print("checklists whose rows disagree (all / box and winter):", n_incons, n_incons_bw)
print("disagreeing rows by (first in box-winter, row in box-winter):", dict(incons_tally))
print("checklists seen again in a later file (all / box and winter):", n_later, n_later_bw)
print("VALID values over all rows:", dict(valid_all))
print("other counters:", dict(stats))
print("combos:", len(combo_list))
print("seconds in all:", round(time.time() - t_start, 1))
print("DONE wrote", OUT + "/recount.json" + SUFFIX, "and", OUT + "/side.json" + SUFFIX)
