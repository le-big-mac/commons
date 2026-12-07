#!/usr/bin/env python3
"""Read the RESULT lines of run-low-*.out and run-high-*.out, print the table,
the two mean rates with their errors, and n = ln(rate ratio) / ln(height ratio)."""
import glob, math, re, sys

def parse(fn):
    res, blocks, settled = None, [], None
    for line in open(fn):
        t = line.split()
        if not t:
            continue
        if t[0] == "RESULT":
            res = {t[i]: float(t[i + 1]) for i in range(1, len(t) - 1, 2)}
        elif t[0] == "block":
            blocks.append(float(t[t.index("rate_in_block") + 1]))
        elif t[0] == "SETTLED":
            settled = line.strip()
    return res, blocks, settled

def mean_sem(v):
    k = len(v)
    mu = sum(v) / k
    sd = math.sqrt(sum((a - mu) ** 2 for a in v) / (k - 1)) if k > 1 else float("nan")
    return mu, sd / math.sqrt(k), sd

out = {}
print("| filling | seed | counted | time | rate | 2<y> all | 2<y> in contact | top centre | Fbot/W flow | 1 - sink | Fbot/W at rest | rest 2<y> |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for name in ("low", "high"):
    rows = []
    for fn in sorted(glob.glob("run-%s-*.out" % name)):
        res, blocks, settled = parse(fn)
        if res is None:
            print("| %s | %s | NOT FINISHED |" % (name, fn))
            continue
        rows.append((res, blocks))
        print("| %s (N=%d) | %d | %d | %.2f | %.4f | %.2f | %.2f | %.2f | %.4f | %.4f | %.6f | %.2f |" % (
            name, res["N"], res["seed"], res["counted"], res["time"], res["rate"],
            res["height_2meany"], res["height_2meany_incontact"], res["top_centre"],
            res["Fbot_over_W"], res["one_minus_sink"], res["rest_Fbot_over_W"], res["rest_height"]))
    out[name] = rows
print()
summ = {}
for name in ("low", "high"):
    rows = out[name]
    if len(rows) < 2:
        continue
    rate = mean_sem([r["rate"] for r, b in rows])
    hall = mean_sem([r["height_2meany"] for r, b in rows])
    hcon = mean_sem([r["height_2meany_incontact"] for r, b in rows])
    top = mean_sem([r["top_centre"] for r, b in rows])
    fb = mean_sem([r["Fbot_over_W"] for r, b in rows])
    allb = [x for r, b in rows for x in b]
    bl = mean_sem(allb)
    summ[name] = (rate, hall, hcon, top)
    print("%s: runs %d  rate %.4f +- %.4f (s.e. of the mean; s.d. of one run %.4f, %.2f%%)" % (
        name, len(rows), rate[0], rate[1], rate[2], 100 * rate[2] / rate[0]))
    print("    300-disc blocks: %d, mean of block rates %.4f, s.d. of one block %.4f, s.e. %.4f" % (
        len(allb), bl[0], bl[2], bl[1]))
    # first half against second half of each run
    fh = mean_sem([sum(b[:5]) / 5 for r, b in rows if len(b) == 10])
    sh = mean_sem([sum(b[5:]) / 5 for r, b in rows if len(b) == 10])
    print("    mean block rate, first 1500 counted %.4f +- %.4f, last 1500 %.4f +- %.4f" % (fh[0], fh[1], sh[0], sh[1]))
    print("    height: 2<y> all %.3f +- %.3f, 2<y> in contact %.3f +- %.3f, top centre %.3f +- %.3f; Fbot/W flow %.4f +- %.4f" % (
        hall[0], hall[1], hcon[0], hcon[1], top[0], top[1], fb[0], fb[1]))
if "low" in summ and "high" in summ:
    (rl, hl_all, hl_con, tl), (rh, hh_all, hh_con, th) = summ["low"], summ["high"]
    lr = math.log(rh[0] / rl[0])
    elr = math.sqrt((rh[1] / rh[0]) ** 2 + (rl[1] / rl[0]) ** 2)
    print()
    print("rate high / rate low = %.5f +- %.5f   (difference %+.2f%% +- %.2f%%)" % (
        rh[0] / rl[0], rh[0] / rl[0] * elr, 100 * (rh[0] / rl[0] - 1), 100 * rh[0] / rl[0] * elr))
    for label, a, b in (("2<y> of discs in contact", hh_con[0], hl_con[0]),
                        ("2<y> of all discs", hh_all[0], hl_all[0]),
                        ("highest centre in contact", th[0], tl[0]),
                        ("number of discs (2)", 2.0, 1.0)):
        lh = math.log(a / b)
        print("n = %+.4f +- %.4f  with height ratio %.4f from %s" % (lr / lh, elr / lh, a / b, label))
    k1, k2 = len(out["low"]), len(out["high"])
    print("(errors are one standard error from the scatter of %d low and %d high runs; t = %.2f on %d degrees of freedom)" % (
        k1, k2, lr / elr, k1 + k2 - 2))
