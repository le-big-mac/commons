# Reader, twenty-second look: the solver's logs of the runs of the stage that the fourteenth names, read by a program of my own:
# the crossover's two infeasibilities, the interior point's objective and last iteration, which simplex the log names, and the
# simplex lines: how many of each kind (first phase "Ph1"; primal infeasibilities and no dual ones; no primal and some dual ones;
# neither), the first of each kind, the last line; and, on every first-phase line, the objective against the sum after "Du:".
# usage: python -I -B rdr22_logs.py LONG-FOLDER
import sys, os, re
LONG = sys.argv[1]
runs = ["d3-boxh-1", "d3-boxi-5", "d3-boxi-6", "d3-boxi-7", "d3-boxi-9", "d3-boxh-2", "d3-boxi-3", "d3-boxi-4", "d3-boxi-8", "d3-boxl-1", "d3-boxl-2", "d3-boxl-3", "d3-boxl-4"]
pat = re.compile(r"^ +(\d+) +(-?[0-9.]+e[+-]\d+) (Ph1|Pr): (\d+)\(([-0-9.e+]+)\); Du: (\d+)\(([-0-9.e+]+)\) (\d+)s$")
for r in runs:
    lg = open(os.path.join(LONG, r + ".pickle.highs.log"), encoding="utf-8", errors="replace").read(); out = open(os.path.join(LONG, r + ".out"), encoding="utf-8", errors="replace").read()
    seed = re.search(r"the corner windows of (\S+)\.pickle are kept", out).group(1); rho = re.search(r"^the box: RHO = ([0-9.]+) centres", out, re.M).group(1); tol = re.search(r"ipm_optimality_tolerance = (\S+)", out).group(1)
    strat = re.search(r"simplex_strategy = (\d+)", out); kept = re.search(r"class's largest: (\d+) of", out).group(1)
    g = lambda p: (re.search(p, lg, re.M).group(1) if re.search(p, lg, re.M) else "-")
    ipm_its = re.findall(r"^ +(\d+)\*? +-?[0-9.]+e[+-]\d+ +-?[0-9.]+e[+-]\d+ +\S+ +\S+ +\S+ +\d+s$", lg, re.M)
    print("%s: numbers %s; box %s; tolerance %s; kept windows' columns %s; simplex_strategy in the print-out: %s; option named in the log: %s" % (r, seed, rho, tol, kept, strat.group(1) if strat else "not set", "simplex_strategy" in lg))
    print("    interior point: %s, last iteration line %s, objective %s; crossover: %s; basic solution: primal infeasibility %s, dual %s; the log names: %s" % (g(r"Status interior point solve: +(\w+)"), ipm_its[-1] if ipm_its else "-", g(r"^ +objective value: +(\S+)"), g(r"Status crossover: +(\w+)"), g(r"basic solution primal infeasibility: +(\S+)"), g(r"basic solution dual infeasibility: +(\S+)"), re.findall(r"^Using EKK .*$", lg, re.M)))
    L = [pat.match(l) for l in lg.split("\n")]; L = [m for m in L if m]
    if not L: print("    no simplex line; summary: %s" % re.findall(r"^(?:Model status|Simplex   iterations|IPM       iterations|Crossover iterations) +: .*$", lg, re.M)); continue
    kind = lambda m: "Ph1" if m.group(3) == "Ph1" else ("Pr>0, Du=0" if int(m.group(4)) > 0 and int(m.group(6)) == 0 else ("Pr=0, Du>0" if int(m.group(4)) == 0 and int(m.group(6)) > 0 else ("Pr=0, Du=0" if int(m.group(4)) == 0 else "Pr>0, Du>0")))
    seq = []
    for m in L:
        k = kind(m)
        if not seq or seq[-1][0] != k: seq.append([k, 0, m, m])
        seq[-1][1] += 1; seq[-1][3] = m
    for k, n, a, b in seq:
        print("    %-11s %3d lines; first: step %s, objective %s, %s %s(%s), Du %s(%s), %s s; last: step %s, objective %s, %s %s(%s), Du %s(%s), %s s" % (k, n, a.group(1), a.group(2), a.group(3), a.group(4), a.group(5), a.group(6), a.group(7), a.group(8), b.group(1), b.group(2), b.group(3), b.group(4), b.group(5), b.group(6), b.group(7), b.group(8)))
    ph1 = [m for m in L if m.group(3) == "Ph1"]
    if ph1:
        bad = [m for m in ph1 if abs(float(m.group(2)) + float(m.group(7))) > 1e-5 * max(1.0, abs(float(m.group(7))))]
        print("    first-phase lines: %d; on which the objective is NOT minus the sum after Du (to the digits printed): %d" % (len(ph1), len(bad)))
    print("    the largest count after Du on a line: %d; the summary: %s" % (max(int(m.group(6)) for m in L), re.findall(r"^(?:Model status|Simplex   iterations|IPM       iterations|Crossover iterations) +: .*$", lg, re.M)))
