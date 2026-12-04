# Peek at the seven zip files: member names, header lines, and tallies of the
# shapes of a few columns over the first rows.  Prints no identifier and no coordinate.
import csv
import io
import re
import sys
import time
import zipfile
from collections import Counter

RAW = sys.argv[1]
NROWS = int(sys.argv[2])
FILES = [
    "PFW_all_1988_1995_May2024_Public.csv.zip",
    "PFW_all_1996_2000_May2024_Public.csv.zip",
    "PFW_all_2001_2005_May2024_Public.csv.zip",
    "PFW_all_2006_2010_May2024_Public.csv.zip",
    "PFW_all_2011_2015_May2024_Public.csv.zip",
    "PFW_all_2016_2020_May2024_Public.csv.zip",
    "PFW_all_2021_2024_May2024_Public.csv.zip",
]
MASK = {"loc_id", "latitude", "longitude", "sub_id", "obs_id"}


def shape(s):
    s = re.sub(r"[A-Za-z]", "A", s)
    s = re.sub(r"[0-9]", "9", s)
    return s


for fn in FILES:
    path = RAW + "/" + fn
    with zipfile.ZipFile(path) as zf:
        infos = zf.infolist()
        print("==", fn)
        for inf in infos:
            print("   member:", inf.filename, "size", inf.file_size, "compressed", inf.compress_size)
        inf = infos[0]
        with zf.open(inf) as raw:
            first = raw.read(3)
            print("   first three bytes:", first)
        with zf.open(inf) as raw:
            txt = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
            rd = csv.reader(txt)
            header = next(rd)
            print("   header:", header)
            low = [h.strip().lower() for h in header]
            ncol = len(header)
            tall = {h: Counter() for h in low}
            nlen = Counter()
            t0 = time.time()
            n = 0
            samples = []
            for row in rd:
                n += 1
                nlen[len(row)] += 1
                if len(row) == ncol:
                    for h, v in zip(low, row):
                        if h in MASK:
                            tall[h][shape(v)] += 1
                        elif h in ("species_code", "alt_full_spp_code"):
                            tall[h][shape(v)] += 1
                        else:
                            tall[h][v] += 1
                    if n <= 3:
                        samples.append(["#" if h in MASK else v for h, v in zip(low, row)])
                if n >= NROWS:
                    break
            dt = time.time() - t0
            print("   rows read:", n, "seconds", round(dt, 2), "row lengths", dict(nlen))
            for s in samples:
                print("   sample:", s)
            for h in low:
                c = tall[h]
                print("   col", repr(h), "distinct", len(c), "most common", c.most_common(8))
