#!/usr/bin/env python3
"""Runs every check and every question with ./reentry (one child at a time),
keeps the raw lines in raw-runs.txt and writes the tables to tables.md and side.txt.
Start it as:  nice -n 15 python3 run_all.py
"""
import math
import os
import subprocess
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, "reentry")
RAW = open(os.path.join(HERE, "raw-runs.txt"), "w")

RE = 6371000.0
MU = 3.986004418e14
G0 = 9.80665


def run(atm, world, form, h0, v0, ang, B, dt, top="slope", follow=0, tmax=2e5):
    args = [EXE, "run", atm, world, form, repr(h0), repr(v0), repr(ang), repr(B), repr(dt),
            top, str(follow), repr(tmax)]
    out = subprocess.run(args, capture_output=True, text=True, check=True).stdout
    RAW.write(out)
    last = [l for l in out.splitlines() if not l.startswith("#")][-1]
    d = {}
    for tok in last.split():
        k, v = tok.split("=", 1)
        d[k] = v
    d["_comments"] = [l for l in out.splitlines() if l.startswith("#")]
    return d


def rho(zkm):
    out = subprocess.run([EXE, "rho", repr(zkm)], capture_output=True, text=True, check=True).stdout
    RAW.write(out)
    d = {}
    for tok in out.split():
        k, v = tok.split("=", 1)
        d[k] = v
    return d


def r2(x):
    """two places after the point, halves up, from the program's print"""
    return str(Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


T = []    # lines of tables.md
S = []    # lines of side.txt (things outside what was asked, and details)

# ---------------------------------------------------------------- check (a)
T.append("CHECK-A")
T.append("| km | 0 | 11 | 20 | 32 | 47 | 51 | 71 | 86 |")
T.append("|---|---|---|---|---|---|---|---|---|")
row = "| kg/m^3 |"
for z in (0, 11, 20, 32, 47, 51, 71, 86):
    row += " %.4e |" % float(rho(float(z))["rho"])
T.append(row)
d86 = rho(86.0)
S.append("86 km: layers give %s, table gives %s (jump %.4f per cent)" % (
    d86["layers_rho"], d86["table_rho"],
    100 * (float(d86["table_rho"]) / float(d86["layers_rho"]) - 1)))
# pressures at the layer bases, at the geometric heights that give H = 11, 20, ... km
r0 = 6356766.0
S.append("pressures at the layer bases (Pa), H km -> p:")
for H in (11000.0, 20000.0, 32000.0, 47000.0, 51000.0, 71000.0):
    z = r0 * H / (r0 - H)
    d = rho(z / 1000.0)
    S.append("  H=%g  z_km=%.6f  p=%s  T=%s  rho=%s" % (H / 1000, z / 1000, d["p"], d["T"], d["layers_rho"]))

# ---------------------------------------------------------------- check (b)
T.append("")
T.append("CHECK-B")
r = RE + 120000.0
v = 8200.0
th = math.radians(1.0)
E = 0.5 * v * v - MU / r
L = r * v * math.cos(th)
a = -MU / (2 * E)
ecc = math.sqrt(1 + 2 * E * L * L / MU ** 2)
rp = a * (1 - ecc)
T.append("conic formula: lowest height %.4f km" % ((rp - RE) / 1000))
for form in ("xy", "vg"):
    for dt in (0.01, 0.005):
        d = run("none", "round", form, 120.0, 8200.0, 1.0, 100.0, dt)
        T.append("form %s, step %g s: lowest %.4f km at %s s; energy kept to %s, angular momentum to %s (greatest relative change); back above 120 km at %s s with %s m/s"
                 % (form, dt, float(d["hmin_km"]), d["t_hmin"], d["dE_rel_max"], d["dL_rel_max"], d["t_end"], d["v_end"]))

# ---------------------------------------------------------------- check (c), (d)
T.append("")
T.append("CHECK-C-D")
T.append("| B | formula g | formula km | program g | program km | step halved: change in g | other form: difference in g |")
T.append("|---|---|---|---|---|---|---|")
Hs = 7200.0
sth = math.sin(math.radians(30.0))
for B in (10.0, 100.0, 1000.0):
    rhoE = 1.225 * math.exp(-150000.0 / Hs)
    amax = 7000.0 ** 2 * sth / (2 * math.e * Hs) * math.exp(rhoE * Hs / (B * sth)) / G0
    hpk = Hs * math.log(1.225 * Hs / (B * sth)) / 1000.0
    d1 = run("exp", "flat", "xy", 150.0, 7000.0, 30.0, B, 0.01, tmax=400.0)
    d2 = run("exp", "flat", "xy", 150.0, 7000.0, 30.0, B, 0.005, tmax=400.0)
    d3 = run("exp", "flat", "vg", 150.0, 7000.0, 30.0, B, 0.01, tmax=400.0)
    T.append("| %g | %.6f | %.4f | %.6f | %.4f | %.1e | %.1e |" % (
        B, amax, hpk, float(d1["peak_g"]), float(d1["peak_h_km"]),
        float(d2["peak_g"]) - float(d1["peak_g"]), float(d3["peak_g"]) - float(d1["peak_g"])))
    S.append("check c, B=%g: plain formula without the starting-density term %.6f g; with it %.6f g; program %s g; v at peak / v0 = %.5f (formula %.5f)"
             % (B, 7000.0 ** 2 * sth / (2 * math.e * Hs) / G0, amax, d1["peak_g"],
                float(d1["peak_v"]) / 7000.0, math.exp(-0.5)))

# ---------------------------------------------------------------- the questions
QS = [
    ("Q1", [(120.0, 7000.0, 30.0, 10.0 ** (k / 5.0), "k=%d" % k) for k in range(18)]),
    ("Q2", [(120.0, 7800.0, 1.5, B, "") for B in (20.0, 60.0, 200.0, 600.0, 2000.0)]),
    ("Q3", [(120.0, 11000.0, 6.5, B, "") for B in (10.0, 100.0, 1000.0, 3162.0)]),
    ("Q4", [(134.4, 12450.0, 8.43, 60.0, "i"), (201.9, 11650.0, 12.77, 133.72, "ii"),
            (93.0, 6660.0, 41.0, 68.4, "iii")]),
]
worst_dt = 0.0
worst_form = 0.0
worst_top = 0.0
worst_dt2 = 0.0
differ2 = []
near = []
q1 = []
for name, entries in QS:
    T.append("")
    T.append(name)
    if name == "Q1":
        T.append("| k | B | g | km |")
        T.append("|---|---|---|---|")
    elif name == "Q3":
        T.append("| B | g | km | end | flattest angle, deg |")
        T.append("|---|---|---|---|---|")
    elif name == "Q4":
        T.append("| entry | B | g | km |")
        T.append("|---|---|---|---|")
    else:
        T.append("| B | g | km |")
        T.append("|---|---|---|")
    for (h0, v0, ang, B, lab) in entries:
        d = run("std", "round", "xy", h0, v0, ang, B, 0.01)
        dh = run("std", "round", "xy", h0, v0, ang, B, 0.005)
        dd = run("std", "round", "xy", h0, v0, ang, B, 0.02)
        dv = run("std", "round", "vg", h0, v0, ang, B, 0.01)
        dz = run("std", "round", "xy", h0, v0, ang, B, 0.01, top="zero")
        g = float(d["peak_g"])
        worst_dt = max(worst_dt, abs(float(dh["peak_g"]) - g))
        worst_dt2 = max(worst_dt2, abs(float(dd["peak_g"]) - g))
        worst_form = max(worst_form, abs(float(dv["peak_g"]) - g))
        worst_top = max(worst_top, abs(float(dz["peak_g"]) - g))
        for other, what in ((dh, "step halved"), (dd, "step doubled"), (dv, "other form"), (dz, "no air above 300 km")):
            if r2(other["peak_g"]) != r2(d["peak_g"]) or r2(other["peak_h_km"]) != r2(d["peak_h_km"]):
                differ2.append("%s B=%g: %s gives %s g at %s km against %s g at %s km" % (
                    name, B, what, other["peak_g"], other["peak_h_km"], d["peak_g"], d["peak_h_km"]))
        frac = (g * 100.0) % 1.0
        if abs(frac - 0.5) < 0.05:
            near.append("%s B=%.4g: %.4f g" % (name, B, g))
        end = {"ground": "came down", "left": "left again", "timeout": "time ran out"}[d["end"]]
        S.append("%s %s B=%.6g: peak %s g at %s km, t=%s s, v=%s m/s, angle %s deg; local greatest values %s; "
                 "end %s at t=%s s, v=%s m/s; flattest angle %s deg at %s km; upward turns %s"
                 % (name, lab, B, d["peak_g"], d["peak_h_km"], d["peak_t"], d["peak_v"], d["peak_angle"],
                    d["nlocal"], d["end"], d["t_end"], d["v_end"], d["angle_min"], d["angle_min_h_km"], d["upturns"]))
        if name == "Q1":
            T.append("| %s | %.4g | %s | %s |" % (lab[2:], B, r2(d["peak_g"]), r2(d["peak_h_km"])))
            q1.append((g, B, lab, d))
        elif name == "Q3":
            T.append("| %g | %s | %s | %s | %.2f |" % (B, r2(d["peak_g"]), r2(d["peak_h_km"]), end, float(d["angle_min"])))
        elif name == "Q4":
            T.append("| %s | %g | %s | %s |" % (lab, B, r2(d["peak_g"]), r2(d["peak_h_km"])))
        else:
            T.append("| %g | %s | %s |" % (B, r2(d["peak_g"]), r2(d["peak_h_km"])))
    if name == "Q1":
        lo = min(q1)
        hi = max(q1)
        T.append("Q1-ANSWER gentlest: %s, B = %.2f, %s g at %s km; hardest: %s, B = %.1f, %s g at %s km; "
                 "the second is %.3f times the first" % (
                     lo[2], lo[1], r2(lo[3]["peak_g"]), r2(lo[3]["peak_h_km"]),
                     hi[2], hi[1], r2(hi[3]["peak_g"]), r2(hi[3]["peak_h_km"]), hi[0] / lo[0]))

T.append("")
T.append("ALL-ENTRIES-OF-QUESTIONS (30): greatest change of the greatest deceleration, in g: "
         "step halved %.1e; step doubled %.1e; other form of the equations %.1e; no air above 300 km %.1e"
         % (worst_dt, worst_dt2, worst_form, worst_top))
T.append("two-place figures that differ between these variants: %s" % ("; ".join(differ2) if differ2 else "none"))
T.append("figures within 0.0005 g of a rounding edge: %s" % ("; ".join(near) if near else "none"))

# ---------------------------------------------------------------- side looks, outside what was asked
S.append("")
S.append("SIDE 1: the entry of question 1 for bodies outside the asked list, and the local scale height")
S.append("k  B  peak_g  peak_km  local_scale_height_km  g_times_scale_height  formula_with_local_scale_height  program/formula")


def scale_height(zkm):
    a1 = float(rho(zkm - 0.05)["rho"])
    a2 = float(rho(zkm + 0.05)["rho"])
    return 0.1 / math.log(a1 / a2)


prod = []
for k in range(-10, 23):
    B = 10.0 ** (k / 5.0)
    d = run("std", "round", "xy", 120.0, 7000.0, 30.0, B, 0.01)
    g = float(d["peak_g"])
    z = float(d["peak_h_km"])
    if z > 0.06:
        hs = scale_height(z)
        form = 7000.0 ** 2 * 0.5 / (2 * math.e * hs * 1000.0) / G0
        S.append("%3d %10.4f %9.4f %9.4f %8.4f %9.3f %9.3f %7.4f %s" % (k, B, g, z, hs, g * hs, form, g / form,
                                                                 "(asked)" if 0 <= k <= 17 else ""))
        if 0 <= k <= 17:
            prod.append((g * hs, g / form, k))
    else:
        S.append("%3d %10.4f %9.4f %9.4f  (greatest at the ground) end=%s" % (k, B, g, z, d["end"]))
S.append("asked eighteen: g x local scale height runs from %.2f to %.2f; program/formula from %.4f to %.4f"
         % (min(prod)[0], max(prod)[0], min(p[1] for p in prod), max(p[1] for p in prod)))

S.append("")
S.append("SIDE 2: question 1's entry, a fine row of bodies between B = 10 and B = 40 (steps of 10^(1/50))")
best = None
for j in range(50, 81):
    B = 10.0 ** (j / 50.0)
    d = run("std", "round", "xy", 120.0, 7000.0, 30.0, B, 0.01)
    S.append("  B=%8.4f  %9.4f g at %8.4f km" % (B, float(d["peak_g"]), float(d["peak_h_km"])))
    if best is None or float(d["peak_g"]) < best[0]:
        best = (float(d["peak_g"]), B, float(d["peak_h_km"]))
S.append("  least in this row: %.4f g at B = %.3f, %.3f km" % best)

S.append("")
S.append("SIDE 3: question 3's entry for heavier bodies than asked")
for B in (5000.0, 7000.0, 10000.0, 12000.0, 14000.0, 16000.0, 20000.0, 50000.0):
    d = run("std", "round", "xy", 120.0, 11000.0, 6.5, B, 0.01)
    S.append("  B=%g: peak %s g at %s km; end=%s t=%s v_end=%s (escape speed there %s); flattest angle %s deg; upward turns %s"
             % (B, r2(d["peak_g"]), r2(d["peak_h_km"]), d["end"], d["t_end"], d["v_end"], d["vesc_end"],
                d["angle_min"], d["upturns"]))

S.append("")
S.append("SIDE 4: question 2's entry, bodies between those asked (B = 20 x 10^(j/10))")
for j in range(0, 21):
    B = 20.0 * 10.0 ** (j / 10.0)
    d = run("std", "round", "xy", 120.0, 7800.0, 1.5, B, 0.01)
    S.append("  B=%9.3f  %8.4f g at %8.4f km" % (B, float(d["peak_g"]), float(d["peak_h_km"])))

open(os.path.join(HERE, "tables.md"), "w").write("\n".join(T) + "\n")
open(os.path.join(HERE, "side.txt"), "w").write("\n".join(S) + "\n")
RAW.close()
print("\n".join(T))
print()
print("\n".join(S))
