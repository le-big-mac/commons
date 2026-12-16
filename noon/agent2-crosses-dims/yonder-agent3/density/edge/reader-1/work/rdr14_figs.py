# Reader, fourteenth look: the figures of section 3 of the tenth addendum against the print-outs of the box steps.
# usage: python -I -B rdr14_figs.py NOTE LONG-FOLDER
import sys, re, os
note = open(sys.argv[1]).read(); L = sys.argv[2]
def X(n): return open(os.path.join(L, n)).read()
# the two tables of the road in the text
rows = re.findall(r'^\| (\d+p?) \| (round the last point|laid ahead) \| ([^|]+) \| ([\d,]+) \| ([\d.]+) \| (\d+) \|$', note, re.M)
print("rows of the road in the text: %d: %s" % (len(rows), " ".join(r[0] for r in rows)))
steps = [r[0] for r in rows]; bad = 0; per = []; diffs = []; exc = []; cols = []; secs = []; rhos = []; wall = []
for tag, kind, rho_t, cols_t, worth_t, sec_t in rows:
    t = X("box-%s.out" % tag)
    seed = re.search(r"the start \(([^)]+)\)", t).group(1)
    m_box = re.search(r"the box: rho = ([\d.]+) centres(?: for the corner windows' numbers \(\d+ of them\), ([\d.]+) for the others')?", t)
    if m_box: rc, rb = m_box.group(1), m_box.group(2) or m_box.group(1)
    else: rc = rb = "%.6f" % float(re.search(r"rho = ([\d.e-]+) centres", t).group(1))
    c = int(re.search(r"columns that can become the largest inside the box: (\d+)", t).group(1))
    blocks = re.search(r"\((?:windows \d+, blocks (\d+)|corner windows \d+, windows with a label I \d+, blocks (\d+): all of them)\)", t)
    s, it = re.search(r"solved in (\d+) s \((\d+) iterations\)", t).groups()
    vbox = float(re.search(r"the programme's value in the box ([\d.]+)", t).group(1))
    left = re.search(r"the duals left the box by at most ([\d.e+-]+)", t).group(1)
    m = re.search(r"THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([\d.]+) centres over a seventh, the beams' excess ([\d.e+-]+) centres a layer \(the programme's value ([\d.]+); before the step ([\d.]+): a gain of ([\d.]+)\)", t)
    ceil_, z, worth, before, gain = m.groups()
    z0 = re.search(r"the start \([^)]+\): the cube's ceiling ([\d.]+) centres over a seventh, the beams' excess ([\d.e+-]+)", t).group(2)
    rho_mine = rc if rc == rb else "%s (corner windows), %s (the others)" % (rc, rb)
    kind_mine = "laid ahead" if seed.startswith("pred-") else "round the last point"
    ok = (rho_mine == rho_t.strip(), "{:,}".format(c) == cols_t, worth == worth_t, s == sec_t, kind_mine == kind)
    if not all(ok): bad += 1
    per.append(int(s) / int(it)); diffs.append(abs(float(worth) - vbox)); exc.append(float(z)); cols.append(c); secs.append(int(s)); rhos += [float(rc), float(rb)]
    print("step %-3s from %-16s %s: rho %s; columns %d (blocks kept: %s%s); worth %s; %s s, %s iterations (%.2f s each); value in the box %.6f (differs by %.1e); beams' excess at the start %s, at the end %s; duals left the box by %s; the text's row agrees: %s" % (
        tag, seed, kind_mine, rho_mine, c, blocks.group(1) or blocks.group(2), "" if blocks.group(1) is None else " OF MORE: SIFTED", worth, s, it, int(s) / int(it), vbox, abs(float(worth) - vbox), z0, z, left, "yes" if all(ok) else "NO " + str(ok)))
print("rows that do not agree: %d of %d" % (bad, len(rows)))
print("columns in play: %d to %d; seconds: %d to %d; rho: %.6f to %.6f (smallest and largest of all sizes), without step 21: %s" % (min(cols), max(cols), min(secs), max(secs), min(rhos), max(rhos), sorted({"%.6f" % r for r in rhos})))
print("seconds an iteration: %.2f to %.2f; the largest difference between the value in the box and the worth with all columns (from the print-outs' six places): %.1e; the beams' excess after a step: %.3e to %.3e" % (min(per), max(per), max(diffs), min(exc), max(exc)))
# the gains
w = {r[0]: float(r[4]) for r in rows}
print("gain of step 21: %.6f; of step 14: %.6f; of 51 over 43: %.6f; gains of 71 to 77: %s" % (w["14"] - w["21"], w["13"] - w["14"], w["43"] - w["51"], " ".join("%.6f" % (w[a] - w[b]) for b, a in zip(["71", "72", "73", "74", "75", "76", "77"], ["61p", "71", "72", "73", "74", "75", "76"]))))
print("0.002890 / 0.001228 = %.3f; 0.000289 / 0.001228 = %.3f; 0.002 * 0.85^3 = %.8f; 0.002 * 0.85^2 = %.8f; 0.004 * 0.85^2 = %.6f; 0.001228 * 0.85 = %.7f; 0.999 * 0.001228 = %.8f" % (0.002890 / 0.001228, 0.000289 / 0.001228, 0.002 * 0.85 ** 3, 0.002 * 0.85 ** 2, 0.004 * 0.85 ** 2, 0.001228 * 0.85, 0.999 * 0.001228))
# the stumps and the step not taken
for tag in ("2", "15", "22", "31", "44", "62", "78", "61"):
    t = X("box-%s.out" % tag); print("box-%s.out: %d lines; ends: %s" % (tag, t.count("\n"), t.strip().split("\n")[-1][:150]))
