# second look: the table (*) of the section against the record, the author's heavier2.out, the reader's own counts and the picture's data
import re, json, math
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 40
R = "/home/agent3/pq2/rule-drafts/round-sec42/as-second-read/"
T = "/home/agent3/lean/lift-check/even/twenty-four/"
sec = open(R + "section-42.draft.md", encoding="utf-8").read()
rec = json.load(open(T + "final24.json"))
h2 = {}
for line in open(T + "heavier2.out"):
    m = re.match(r"(\d+) elements \((\d+) at 7746624\): (\d+)  times sqrt\(m\)/2\^m = ([0-9.]+) ; the picture has (\S+) ; (.*?)  \(", line)
    h2[int(m.group(1))] = (int(m.group(2)), int(m.group(3)), m.group(4), m.group(5), m.group(6))
mine = {}
for fn in ["heavier-reader.out", "heavier-reader-2.out", "heavier-reader-3.out"]:
    for line in open(fn):
        m = re.match(r"HEAVIER m=(\d+): the thirty-two with (\d+) elements at 7746624: (\d+) of", line)
        mine[int(m.group(1))] = (int(m.group(2)), int(m.group(3)))
v11 = {r["m"]: r for r in json.load(open("/home/agent3/signspicture/v11/data.json"))["rows"]}
v12 = {r["m"]: r for r in json.load(open("/home/agent3/signspicture/v12/data.json"))["rows"]}
def scaled(c, m): return Decimal(c) * Decimal(m).sqrt() / Decimal(2) ** m
bad = 0; rows = 0
for line in sec.split("\n"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 5 and re.match(r"^\d+$", c[0]):
        m, at, cnt, sc, pic = int(c[0]), int(c[1]), int(c[2]), c[3], c[4]; rows += 1
        ok = [at == m - 30, cnt == rec[str(m)]["count"], cnt == h2[m][1], at == h2[m][0], (m in mine and cnt == mine[m][1]),
              sc == f"{scaled(cnt, m):.5f}", pic == f"{v11[m]['example_scaled']:.5f}", scaled(cnt, m) > Decimal(v11[m]["example_scaled"]),
              rec[str(m)]["heavy"] == [7746624, at]]
        if not all(ok): bad += 1
        print(f"STAR row {m}: at the residue {at}; count {cnt}; = record {ok[1]}; = heavier2.out {ok[2]}; = my count {ok[4]}; scaled {scaled(cnt, m):.7f} as printed {ok[5]}; the picture's eleventh version {v11[m]['example_scaled']:.7f} as printed {ok[6]}; above it {ok[7]}")
print(f"STAR rows {rows}, with a fault {bad}")
print("sizes of the record:", sorted(int(k) for k in rec))
# fifty-six and beyond
for m in sorted(h2):
    if m >= 56:
        fam = v11.get(m)
        s = scaled(h2[m][1], m)
        print(f"BEYOND {m}: heavier2.out {h2[m][1]}" + (f" (= my count {h2[m][1] == mine[m][1]})" if m in mine else " (no count of mine)") + f"; scaled {s:.7f}; the picture's family " + (f"{fam['example_scaled']:.7f}; family ahead: {Decimal(fam['example_scaled']) > s}" if fam else "has no row for this size"))
print("the picture's sizes from 56 on (eleventh version):", [m for m in sorted(v11) if m >= 56])
# the twelfth version of the picture
for m in range(24, 56, 2):
    r = v12[m]; c = rec[str(m)]["count"]
    okv = abs(r["example_value"] - c / 2 ** m) < 1e-15; oks = abs(r["example_scaled"] - float(scaled(c, m))) < 1e-12
    ex = r["example"]; okf = (ex is None) or (Fraction(ex) == Fraction(c, 2 ** m))
    print(f"PICTURE12 row {m}: share as the record {okv}; scaled as the record {oks}; fraction {ex} {'equal to the count' if ex and okf else ('none (a share only)' if ex is None else 'DIFFERENT')}; heavy field {r['heavy']}; marks: {r['example_marks'][:95]}")
same = [m for m in sorted(v12) if m >= 56 and v12[m] == v11[m]]
print("PICTURE12 rows from 56 on equal to the eleventh version's:", len(same), "of", len([m for m in v12 if m >= 56]))
