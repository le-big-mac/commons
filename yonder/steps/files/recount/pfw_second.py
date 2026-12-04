# A second count by another road, as a check on pfw_recount.py: plain splitting of byte lines
# (no csv module), sets of checklists by winter (no bit codes).  It also splits the checklists
# without a VALID=1 row into empty ones (a `nobird` row) and the rest.
# Writes counts only (second.json); no identifier, no coordinate.
# usage: python -I -B pfw_second.py RAW_DIR OUT_DIR
import csv
import io
import json
import sys
import time
import zipfile
from collections import Counter
from fractions import Fraction

RAW = sys.argv[1]
OUT = sys.argv[2]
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
NAMES = ["northern cardinal", "red-bellied woodpecker", "white-breasted nuthatch", "purple finch",
         "blue jay", "pine grosbeak", "pine siskin"]
CODE = {b"norcar": 0, b"norcar1": 0, b"rebwoo": 1, b"whbnut": 2, b"whbnut2": 2,
        b"purfin": 3, b"purfin1": 3, b"purfin2": 3, b"blujay": 4, b"pingro": 5, b"pinsis": 6}
EXPECT = [b"LOC_ID", b"LATITUDE", b"LONGITUDE", b"SUBNATIONAL1_CODE", b"ENTRY_TECHNIQUE", b"SUB_ID", b"OBS_ID",
          b"Month", b"Day", b"Year", b"PROJ_PERIOD_ID", b"SPECIES_CODE", b"alt_full_spp_code", b"HOW_MANY",
          b"PLUS_CODE", b"VALID", b"REVIEWED"]

s_all = [set() for _ in range(NW)]        # every checklist of box and winter
s_bird = [set() for _ in range(NW)]       # ... with a row that is not `nobird`
s_valid = [set() for _ in range(NW)]      # ... with a row of VALID 1
s_with = [[set() for _ in range(NW)] for _ in NAMES]
months = Counter()
odd_lines = 0
rows_all = 0
t_start = time.time()
for fn in FILES:
    t0 = time.time()
    n = 0
    with zipfile.ZipFile(RAW + "/" + fn) as zf:
        infos = zf.infolist()
        assert len(infos) == 1
        with zf.open(infos[0]) as raw:
            br = io.BufferedReader(raw, buffer_size=1 << 20)
            header = br.readline().rstrip(b"\r\n").split(b",")
            assert header[:17] == EXPECT and len(header) == 24, header
            for line in br:
                n += 1
                p = line.split(b",")
                if len(p) != 24:
                    odd_lines += 1
                    p = [x.encode("latin-1") for x in next(csv.reader([line.decode("latin-1")]))]
                    if len(p) != 24:
                        raise SystemExit("a line that is not 24 fields even by csv")
                mo = p[7]
                months[mo] += 1
                if mo == b"12":
                    w = int(p[9])
                elif mo == b"1" or mo == b"2":
                    w = int(p[9]) - 1
                else:
                    continue
                if w < 1988 or w > 2023:
                    continue
                la = float(p[1])
                if la < 40.0 or la > 47.0:
                    continue
                lo = float(p[2])
                if lo < -95.0 or lo > -67.0:
                    continue
                i = w - 1988
                sub = p[5]
                k = int(sub[1:])
                s_all[i].add(k)
                sp = p[11]
                if sp != b"nobird":
                    s_bird[i].add(k)
                if p[15] == b"1":
                    s_valid[i].add(k)
                    b = CODE.get(sp)
                    if b is not None:
                        s_with[b][i].add(k)
    rows_all += n
    print(fn, "rows", n, "seconds", round(time.time() - t0, 1), flush=True)

N_all = [len(s) for s in s_all]
N_bird = [len(s) for s in s_bird]
N_valid = [len(s) for s in s_valid]
n_with = {NAMES[b]: [len(s) for s in s_with[b]] for b in range(len(NAMES))}
# a checklist counted in two winters would be a fault of the data or of the program
union = set()
tot = 0
for s in s_all:
    union |= s
    tot += len(s)
second = {"winters": WINTERS, "checklists": N_all, "checklists with a row that is not nobird": N_bird,
          "checklists with a row of VALID 1": N_valid, "with": n_with,
          "rows in all": rows_all, "lines of another length by plain splitting": odd_lines,
          "month values over all rows": {k.decode("latin-1"): v for k, v in sorted(months.items())},
          "checklists in two winters": tot - len(union)}
with open(OUT + "/second.json", "w") as f:
    json.dump(second, f)
    f.write("\n")

with open(OUT + "/recount.json") as f:
    rc = json.load(f)
print("rows in all:", rows_all, " lines of another length by plain splitting:", odd_lines)
print("month values:", second["month values over all rows"])
print("checklists in two winters:", tot - len(union))
print("AGREES with recount.json on winters:", rc["winters"] == WINTERS)
print("AGREES with recount.json on checklists:", rc["checklists"] == N_all)
for name in NAMES:
    print("AGREES with recount.json on", name, ":", rc["with"][name] == n_with[name])
print("checklists, all:", sum(N_all), " with a row not nobird:", sum(N_bird), " with a VALID=1 row:", sum(N_valid))
print("empty (nobird only) by winter:", [N_all[i] - N_bird[i] for i in range(NW)])
print("with rows but none VALID=1, by winter:", [N_bird[i] - N_valid[i] for i in range(NW)])


def peaks(n, N):
    s = [Fraction(2 * n[i] + 1, 2 * N[i]) for i in range(NW)]
    return [WINTERS[i] for i in range(1, NW - 1) if s[i] > s[i - 1] and s[i] > s[i + 1]]


for label, N in (("all checklists (the count as worded)", N_all),
                 ("empty checklists left out", N_bird),
                 ("only checklists with a VALID=1 row", N_valid)):
    print("== peaks over", label, "==")
    for name in NAMES:
        p = peaks(n_with[name], N)
        base = peaks(n_with[name], N_all)
        note = "" if p == base else "   CHANGED: lost %s gained %s" % ([w for w in base if w not in p], [w for w in p if w not in base])
        print("  ", name + ":", ", ".join(str(w) for w in p) + note)
print("seconds in all:", round(time.time() - t_start, 1))
print("DONE")
