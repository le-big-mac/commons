# the class structure of the table's multisets, the table's columns from the reader's own counts, the scaled values
import json, math, re, sys
from collections import Counter
rec = json.load(open("/home/agent3/lean/lift-check/even/twenty-four/final24.json"))
mine = {}
for fn in ["count-24.out", "count-26-36.out"]:
    for line in open(fn):
        if line.startswith("RESULT"):
            m = int(re.search(r"m=(\d+)", line).group(1))
            mine[m] = {int(k): v for k, v in json.loads(line.split("first=")[1]).items()}
def is_pow(d, p):
    while d % p == 0: d //= p
    return d == 1
for key in ["24", "26", "28", "30", "32", "34", "36"]:
    r = rec[key]; m = r["m"]; n = r["n"]; P = r["pairs"]; f = mine[m]
    tot = sum(f.values())
    sum0 = f.get(1, 0)
    p3 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 3))
    p5 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 5))
    p7 = sum(v for d, v in f.items() if d > 1 and is_pow(d, 7))
    w11 = sum(v for d, v in f.items() if d % 11 == 0 or d % 13 == 0)
    mixed = 0
    for d, v in f.items():
        if d % 11 == 0 or d % 13 == 0: continue
        j = 0; e = d
        while e % 3 == 0: e //= 3; j += 1
        if j >= 1 and e > 1 and (is_pow(e, 5) or is_pow(e, 7)): mixed += v
    rest = tot - sum0 - p3 - p5 - p7 - w11 - mixed
    scaled = tot * math.sqrt(m) / 2 ** m
    print(f"TABLE m={m}: total {tot} of {2**m}; scaled {scaled:.5f}; sum0 {sum0}; powers of 3 {p3}; powers of 5 {p5}; 7 {p7}; mixed with 3 {mixed}; with 11 or 13 {w11}; in no column {rest}; "
          f"equal to the record's columns: {(sum0, p3, p5, p7, mixed, w11) == (r['sum0'], r['powers3'], r['powers5'], r['powers7'], r['mixed'], r['with11or13'])}; picture had {r['picture_had']}" + (f" scaled {r['picture_had']*math.sqrt(m)/2**m:.5f}" if r['picture_had'] else ""))
def classes(P, q):
    c = Counter(b % q for b in P)
    return sorted((2 * v for v in c.values()), reverse=True)
def describe(name, P, n):
    print(f"STRUCTURE {name} on Z_{n}:")
    j = 1
    while n % 3 ** j == 0:
        q = 3 ** j
        # which classes mod 3^(j-1) part at level j
        par = {}
        for b in P: par.setdefault(b % (q // 3), Counter())[b % q] += 2
        parting = [sorted(c.values(), reverse=True) for c in par.values() if len(c) > 1]
        print(f"   modulo {q}: classes {classes(P, q)}; parting at this level: {parting}")
        j += 1
    small = [b for b in P if Counter(x % 3 for x in P)[b % 3] == 1]
    print(f"   the small pairs (alone in their class modulo 3): {small}")
    for p in (5, 7, 11, 13, 25):
        if n % p == 0:
            c = {}
            for b in P: c.setdefault(b % p, []).append(b)
            cls = sorted(c.values(), key=lambda v: -len(v))
            where = [k for k, v in c.items() if any(s in v for s in small)]
            alone = [sorted(v) == sorted(small) for k, v in c.items() if any(s in v for s in small)]
            print(f"   modulo {p}: classes {[2*len(v) for v in cls]} (of {p}); the small pairs lie in class(es) {where}; they are together and alone in one class: {alone == [True]}")
describe("24 (table)", rec["24"]["pairs"], rec["24"]["n"])
describe("24 first find 3205812 (p24-a)", [195, 234, 660, 2163, 2745, 3057, 3301, 4527, 6294, 6311, 7338, 7377], 8505)
describe("24 p24-d", [1710, 4509, 4509, 4611, 7067, 9198, 10042, 12900, 14703, 20778, 21021, 24429], 25515)
describe("24 q24-301", [1190, 1330, 1371, 1563, 3042, 3972, 5016, 5979, 6228, 6504, 6828, 7146], 8505)
describe("24 u24-20-2-2", [245, 516, 729, 3897, 4375, 4917, 5919, 6093, 6318, 7293, 7296, 7701], 8505)
for k in ["26", "28", "30", "32"]:
    describe(k + " (table)", rec[k]["pairs"], rec[k]["n"])
