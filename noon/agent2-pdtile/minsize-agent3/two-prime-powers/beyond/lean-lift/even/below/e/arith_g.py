"""The arithmetic of part 3 (e), in integers. Reads the two number files of T200,
T24's "Given" (cut from its text), T200's inputs200.out and sa's np-star.tsv.
Writes arith_e.json and prints result lines."""
import hashlib, json, re, sys
from math import comb, isqrt

EV = "/home/agent3/lean/lift-check/even/"
T200 = EV + "below/t200/result.final.md"
CIRC = EV + "below/t200/numbers-200-circ.tsv"
STAR = EV + "below/t200/numbers-200-star.tsv"
INP = EV + "below/t200/inputs200.out"
T24 = EV + "round24e/t24/result.final.md"
SA = EV + "below/sa/np-star.tsv"
L1 = EV + "below/l1/result.final.md"
out = {}

def flat(path):
    with open(path, encoding="utf-8") as f:
        return re.sub(r"\s+", " ", f.read())

def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def one(pattern, text, what):
    ms = re.findall(pattern, text)
    assert len(ms) == 1, (what, len(ms))
    return ms[0]

def share_up(X, m, places=5):
    """smallest k/10^places with k/10^places >= X*sqrt(m)/2^m"""
    v = X * X * m * 10 ** (2 * places)
    k = isqrt(v // 4 ** m)
    while k * k * 4 ** m < v:
        k += 1
    return k

def fmt(k, places=5):
    s = str(k).rjust(places + 1, "0")
    return s[:-places] + "." + s[-places:]

t200 = flat(T200)
# hashes as T200's text prints them
h_circ = one(r"`numbers-200-circ\.tsv` \(sha256 `([0-9a-f]{64})`\)\. 2\.", t200, "circ hash")
h_star = one(r"`numbers-200-star\.tsv` \(sha256 `([0-9a-f]{64})`\) and", t200, "star hash")
h_sa = one(r"second column of `np-star\.tsv` \(sha256 `([0-9a-f]{64})`\)", t200, "sa hash")
assert sha(CIRC) == h_circ and sha(STAR) == h_star
out["hash_circ_ok"] = True; out["hash_star_ok"] = True
print("RESULT hashes of the two number files equal those printed in T200's final text: True")

def read_table(path):
    rows = {}
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    assert lines[0].startswith("#") and lines[1].startswith("size\t")
    for ln in lines[2:]:
        if not ln:
            continue
        c = ln.split("\t")
        assert len(c) == 13, len(c)
        r = int(c[0])
        rows[r] = dict(par=c[1], npnu=int(c[2]), b=int(c[3]), os=(int(c[7]) if c[7] else None),
                       share=c[10], closes=c[12])
    return rows

circ, star = read_table(CIRC), read_table(STAR)
assert sorted(circ) == list(range(18, 201)) == sorted(star)
out["sizes_in_file"] = len(circ)

# --- even 26..200, both statements
for name, tab in (("circ", circ), ("star", star)):
    ev = [m for m in range(26, 201, 2)]
    fails = [m for m in ev if not tab[m]["b"] ** 2 * m < 4 ** m]
    sh = {m: share_up(tab[m]["b"], m) for m in ev}
    mx = max(ev, key=lambda m: sh[m])
    # the file's own column
    diff = [m for m in ev if fmt(sh[m]) != tab[m]["share"] or tab[m]["closes"] != "yes"]
    out[f"even26_{name}"] = dict(count=len(ev), fails=fails, largest=fmt(sh[mx]), at=mx,
                                 at200=fmt(sh[200]), at26=fmt(sh[26]), file_column_differs=diff)
    print(f"RESULT {name}: X(m)^2*m < 4^m at the even sizes 26..200: sizes {len(ev)}, failing {fails}; "
          f"largest share {fmt(sh[mx])} at {mx}; my shares against the file's column differ at {diff}")

# --- even 18..24 (the same in both files)
ev = [18, 20, 22, 24]
assert all(circ[m]["b"] == star[m]["b"] for m in ev)
fails = [m for m in ev if not circ[m]["b"] ** 2 * m < 4 ** m]
sh = {m: share_up(circ[m]["b"], m) for m in ev}
out["even18"] = dict(b={m: circ[m]["b"] for m in ev}, fails=fails, shares={m: fmt(sh[m]) for m in ev},
                     largest=fmt(max(sh.values())), at=max(ev, key=lambda m: sh[m]))
print(f"RESULT even 18..24: b = {[circ[m]['b'] for m in ev]}; b^2*m < 4^m failing {fails}; shares {[fmt(sh[m]) for m in ev]}")
# the four numbers as T200 (I*) (b) prints them
p = one(r"at most b\(r\) = ([0-9, ]+) bad signings \(T26 \(I\)'s numbers\)", t200, "b18")
assert [int(x) for x in p.split(",")] == [circ[m]["b"] for m in ev]
print("RESULT b(18..24) of the file equal the four numbers printed in T200 (I*) (b): True")

# --- odd 19..199, both statements
for name, tab in (("circ", circ), ("star", star)):
    od = list(range(19, 200, 2))
    fails = [r for r in od if not tab[r]["b"] ** 2 * r < 4 ** r]
    sh = {r: share_up(tab[r]["b"], r) for r in od}
    mx = max(od, key=lambda r: sh[r])
    osle = all(tab[r]["os"] <= tab[r]["b"] for r in od)
    out[f"odd19_{name}"] = dict(count=len(od), fails=fails, largest=fmt(sh[mx]), at=mx,
                                at199=fmt(sh[199]), os_le_b=osle)
    print(f"RESULT {name}: b(r)^2*r < 4^r at the odd sizes 19..199: sizes {len(od)}, failing {fails}; "
          f"largest share {fmt(sh[mx])} at {mx}; share at 199 {fmt(sh[199])}")

# --- the numbers up to 17: T24's "Given" (cut from its text) and inputs200.out
t24 = flat(T24)
p = one(r"\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23 \(", t24, "T24 b")
b24 = [int(x) for x in p.split(",")]
assert len(b24) == 23
with open(INP, encoding="utf-8") as f:
    inp = f.read().split("\n")
ln = [l for l in inp if l.startswith("T24 Given b ")]
assert len(ln) == 1
d = {int(k): int(v) for k, v in re.findall(r"(\d+): (\d+)", ln[0])}
assert [d[r] for r in range(1, 24)] == b24
out["inputs_equal_T24_given_b"] = True
print("RESULT b(1..23) of inputs200.out equal the list cut from T24's paragraph 'Given': True")
small = {r: b24[r - 1] for r in range(1, 18)}
fails = [r for r in small if not small[r] ** 2 * r < 4 ** r]
sh = {r: share_up(small[r], r) for r in small}
ev = [r for r in small if r % 2 == 0]; od = [r for r in small if r % 2 == 1]
mxe = max(ev, key=lambda r: sh[r]); mxo = max(od, key=lambda r: sh[r])
# c_m <= b(m)/2^m at even m (the lower side)
low = [r for r in ev if not comb(r, r // 2) <= small[r]]
out["small"] = dict(b=small, fails=fails, shares={r: fmt(sh[r]) for r in small},
                    largest_even=fmt(sh[mxe]), at_even=mxe, largest_odd=fmt(sh[mxo]), at_odd=mxo,
                    Z_above_b=low)
print(f"RESULT sizes 1..17: b = {[small[r] for r in small]}; b^2*r < 4^r failing {fails}; "
      f"largest share even {fmt(sh[mxe])} at {mxe}, odd {fmt(sh[mxo])} at {mxo}; Z(r) > b(r) at even r: {low}")
# os(15), os(17) and the other small lists as T200 (4) and (I*) (b) print them
p = one(r"has at most (\d+) \((\d+)\) bad signings with a sum other than ±3\.", t200, "os15")
out["os15_17"] = [int(p[0]), int(p[1])]
print(f"RESULT os(15), os(17) as T200 (I*) (b) prints them: {out['os15_17']}; the file's head line has them: "
      f"{('os(15) = %d' % int(p[0])) in open(CIRC, encoding='utf-8').readline() and ('os(17) = %d' % int(p[1])) in open(CIRC, encoding='utf-8').readline()}")

# --- the third column against sa's file
try:
    assert sha(SA) == h_sa
    with open(SA, encoding="utf-8") as f:
        sal = [l.split("\t") for l in f.read().split("\n") if l and not l.startswith("#")]
    head = sal[0]
    ic = [i for i, h in enumerate(head) if h == "NP° (without Lemma J, J′)"]
    assert len(ic) == 1, head
    sat = {int(c[0]): (int(c[1]), int(c[ic[0]])) for c in sal[1:]}
    dc = [m for m in range(26, 201, 2) if circ[m]["npnu"] != sat[m][1]]
    ds = [m for m in range(26, 201, 2) if star[m]["npnu"] != sat[m][0]]
    out["sa_file"] = dict(hash_ok=True, circ_differs=dc, star_differs=ds, column=ic[0] + 1,
                          sizes=len(range(26, 201, 2)))
    print(f"RESULT sa's np-star.tsv (hash as T200 (3*) prints it: True): column {ic[0]+1} against the circ file's NP at 26..200 differs at {dc}; "
          f"column 2 against the star file's NP differs at {ds}")
except Exception as e:  # told, not hidden
    out["sa_file"] = dict(error=repr(e))
    print("RESULT sa's file: NOT compared:", repr(e))

# --- above 200: (5/4) c_m sqrt m < 1 (even), (3/4) c_r sqrt r < 1 (odd)
TOP = 4000
fe = [m for m in range(202, TOP + 1, 2) if not 25 * comb(m, m // 2) ** 2 * m < 16 * 4 ** m]
fo = [r for r in range(201, TOP + 1, 2) if not 9 * comb(r, r // 2) ** 2 * r < 16 * 4 ** r]
def sh_frac(num, den, binom, m, places=6):
    v = num * num * binom * binom * m * 10 ** (2 * places)
    w = den * den * 4 ** m
    k = isqrt(v // w)
    while k * k * w < v:
        k += 1
    return k
s202 = sh_frac(5, 4, comb(202, 101), 202); s4000 = sh_frac(5, 4, comb(TOP, TOP // 2), TOP)
s201 = sh_frac(3, 4, comb(201, 100), 201); s3999 = sh_frac(3, 4, comb(TOP - 1, (TOP - 1) // 2), TOP - 1)
# the general step: (5/4)^2 * 2/pi < c^2 with pi from below as L1's part 4 has it
l1 = flat(L1)
pl = one(r"π enters as (3\.\d+) < π < 3\.\d+", l1, "pi")
from fractions import Fraction as F
pi_lo = F(pl)
c_a = F(one(r"< \(5/4\)·√\(2/π\)/√m < (0\.\d+)/√m < 1/√m for every even m > 200\.\*\*", flat(EV + "below/l2a/result.as-returned.md"), "c a"))
c_b = F(one(r"< \(5/4\)·√\(2/π\)/√m < (0\.\d+)/√m < 1/√m for every even m > 200\.\*\*", flat(EV + "below/l2b/result.as-returned.md"), "c b"))
gen_a = F(25, 16) * 2 / pi_lo < c_a ** 2 < 1
gen_b = F(25, 16) * 2 / pi_lo < c_b ** 2 < 1
gen_o = F(9, 16) * 2 / pi_lo < 1
# (3/4) sqrt(2/pi) rounded up at six places
k = isqrt(int(F(9, 16) * 2 / pi_lo * 10 ** 12));
while F(k * k, 10 ** 12) < F(9, 16) * 2 / pi_lo: k += 1
out["above200"] = dict(top=TOP, even_fail=fe, odd_fail=fo, even_count=len(range(202, TOP + 1, 2)),
                       odd_count=len(range(201, TOP + 1, 2)), s202=fmt(s202, 6), s_top=fmt(s4000, 6),
                       s201=fmt(s201, 6), s_topodd=fmt(s3999, 6), pi_lo=pl, c_a=str(float(c_a)), c_b=str(float(c_b)),
                       gen_a=gen_a, gen_b=gen_b, gen_o=gen_o, odd_const=fmt(k, 6))
print(f"RESULT even m 202..{TOP}: 25*Z(m)^2*m < 16*4^m failing {fe} (sizes {len(range(202, TOP+1, 2))}); "
      f"(5/4)c_m sqrt m rounded up: {fmt(s202,6)} at 202, {fmt(s4000,6)} at {TOP}")
print(f"RESULT odd r 201..{TOP-1}: 9*M(r)^2*r < 16*4^r failing {fo} (sizes {len(range(201, TOP+1, 2))}); "
      f"(3/4)c_r sqrt r rounded up: {fmt(s201,6)} at 201, {fmt(s3999,6)} at {TOP-1}")
print(f"RESULT with pi > {pl} (L1's part 4): (25/16)(2/pi) < {c_a}^2 < 1: {gen_a}; < {c_b}^2 < 1: {gen_b}; (9/16)(2/pi) < 1: {gen_o}; (3/4)sqrt(2/pi) <= {fmt(k,6)}")

pc = re.findall(r"X°\((\d+)\) = (\d+)", t200); ps = re.findall(r"X\\\*\((\d+)\) = (\d+)", t200)
dc = sorted({int(m) for m, v in pc if circ[int(m)]["b"] != int(v)}); ds = sorted({int(m) for m, v in ps if star[int(m)]["b"] != int(v)})
out["printed"] = dict(circ_sizes=len({m for m, v in pc}), star_sizes=len({m for m, v in ps}), circ_differs=dc, star_differs=ds)
print(f"RESULT numbers X°(m) printed in T200's final text: {len({m for m, v in pc})} sizes, differing from the file at {dc}; X*(m): {len({m for m, v in ps})} sizes, differing at {ds}")
# ---- added for the revision
def up6(num, den):
    """smallest k with k/10^6 >= num/den"""
    k = num * 10 ** 6 // den
    while k * den < num * 10 ** 6: k += 1
    return k
allb = dict(small); allb.update({r: circ[r]["b"] for r in circ})
allbs = dict(small); allbs.update({r: star[r]["b"] for r in star})
C6 = 997356; O6 = 598414
f1 = [m for m in range(1, 201) if not allb[m] ** 2 * m * 10 ** 12 < C6 ** 2 * 4 ** m]
f1o = [m for m in range(1, 201, 2) if not allb[m] ** 2 * m * 10 ** 12 < O6 ** 2 * 4 ** m]
shall = {m: share_up(allb[m], m) for m in range(1, 201)}
mxall = max(shall, key=lambda m: shall[m]); mxodd = max(range(1, 201, 2), key=lambda m: shall[m])
u1 = [m for m in range(2, 201, 2) if not 4 * (allb[m] - comb(m, m // 2)) <= comb(m, m // 2)]
u1s = [m for m in range(2, 201, 2) if not 4 * (allbs[m] - comb(m, m // 2)) <= comb(m, m // 2)]
ex = {m: up6(allb[m] - comb(m, m // 2), comb(m, m // 2)) for m in range(2, 201, 2)}
exs = {m: up6(allbs[m] - comb(m, m // 2), comb(m, m // 2)) for m in range(2, 201, 2)}
mex = max(ex, key=lambda m: ex[m]); mexs = max(exs, key=lambda m: exs[m])
low = [m for m in range(2, 201, 2) if not comb(m, m // 2) <= allb[m]]
u2 = [r for r in range(1, 201, 2) if not 5 * allb[r] <= 4 * comb(r, r // 2)]
u2eq = [r for r in range(1, 201, 2) if 5 * allb[r] == 4 * comb(r, r // 2)]
t24v = {r: b24[r - 1] for r in range(18, 24)}; tabv = {r: circ[r]["b"] for r in range(18, 24)}
cl = {m: circ[m]["closes"] for m in (18, 20, 22, 24)}
tq = {m: 9 * m < 64 for m in (4, 6, 8)}
c5 = F(25, 16) * 2 / pi_lo; c3 = F(9, 16) * 2 / pi_lo
pu = one(r"π enters as 3\.\d+ < π < (3\.\d+)", l1, "pi up"); pi_hi = F(pu)
out["rev"] = dict(c_fail=f1, c_fail_odd=f1o, largest_all=fmt(shall[mxall]), at_all=mxall, largest_odd=fmt(shall[mxodd]), at_odd=mxodd,
    u1_fail=u1, u1_fail_star=u1s, excess=fmt(ex[mex], 6), excess_at=mex, excess_star=fmt(exs[mexs], 6), excess_star_at=mexs, lower_fail=low,
    u2_fail=u2, u2_equal=u2eq, t24_18_23=list(t24v.values()), table_18_23=list(tabv.values()),
    table_ge_t24=all(tabv[r] >= t24v[r] for r in t24v), closes_18_24=list(cl.values()), tq_4=tq[4], tq_6=tq[6], tq_8=tq[8],
    b2_is_2=small[2] == 2, b4_is_Z4=small[4] == comb(4, 2),
    c997356=c5 < F(997356, 10 ** 6) ** 2, c997355=F(25, 16) * 2 / pi_hi < F(997355, 10 ** 6) ** 2,
    c598414=c3 < F(598414, 10 ** 6) ** 2, c598413=F(9, 16) * 2 / pi_hi < F(598413, 10 ** 6) ** 2, pi_hi=pu,
    sha_inp=sha(INP), sha_t24=sha(T24))
for k, v in out["rev"].items():
    print("RESULT rev", k, ":", v)
# ---- added for the last replacements
eb2 = flat(EV + "below/report-referee-eb-2.md")
lo, hi = (int(x) for x in one(r"up to m = (\d+) and is at or above it at m = (\d+)", eb2, "thr"))
c355 = [m for m in range(1, 201) if not allb[m] ** 2 * m * 10 ** 12 < 997355 ** 2 * 4 ** m]
def below(m, c):
    Zm = comb(m, m // 2)
    return 25 * Zm * Zm * m * 10 ** 12 < 16 * c * c * (1 << (2 * m))
br = flat(EV + "root/brief-root.md")
qv = [F(x.strip()) for x in one(r"β\(3\), …, β\(8\) = ([0-9/, ]+);", br, "Q values").split(",")]
out["rev2"] = dict(thr_lo=lo, thr_hi=hi, thr_lo_below=below(lo, 997355), thr_hi_below=below(hi, 997355),
                   thr_hi_below_356=below(hi, 997356), c355_fail=c355, hi_minus_lo=hi - lo,
                   tq_equal=(len(qv) == 6 and all(qv[i] == F(small[3 + i], 2 ** (3 + i)) for i in range(6))),
                   b1_is_0=small[1] == 0)
for k, v in out["rev2"].items():
    print("RESULT rev2", k, ":", v)
with open("arith_g.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, ensure_ascii=False, sort_keys=True)
print("RESULT arith_g.py done")
