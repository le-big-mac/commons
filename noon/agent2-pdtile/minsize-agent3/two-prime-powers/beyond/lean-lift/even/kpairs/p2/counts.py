"""Adds up the counts of the test outputs (by kind)."""
import re, glob
def parse(fn):
    d = {}
    for line in open(fn):
        m = re.match(r"^(.*?): (\d+)$", line.rstrip())
        if m: d[m.group(1)] = int(m.group(2))
    return d
groups = {"hand (test_J.py hand)": ["test_J_hand.out"], "exhaustive (test_J.py exh)": ["test_J_exh.out"], "planted, one to three cells (test_J2.py, seeds 11, 12)": ["test_J2_seed11.out", "test_J2_seed12.out"],
          "22 elements, structures A, B, C (test_k2.py, seed 21)": ["test_k2_seed21.out"], "22 elements, structures C, C' (test_k2c.py, seeds 41, 42)": ["test_k2c_seed41.out", "test_k2c_seed42.out"]}
tot = {}
for name, fns in groups.items():
    s = {}
    for fn in fns:
        for k, v in parse(fn).items(): s[k] = s.get(k, 0) + v
    dec = s.get('decorations', 0); pairs = s.get('(i) pairs (D, p^a)', 0); nsf = s.get('(i) pairs with NS false', 0)
    cases = s.get('(ii) cases (D, p^a, q^b) with NS', 0) + s.get('(ii) cases with NS', 0)
    pos = sum(v for k, v in s.items() if k.startswith('(ii) P(N_d) > 0'))
    pos_nc = sum(v for k, v in s.items() if k.startswith('(ii) P(N_d) > 0, kind two+'))
    pos_k = {}
    for k, v in s.items():
        m = re.match(r"\(ii\) P\(N_d\) > 0, kind (\S+), k = (\d+)", k)
        if m: pos_k[(m.group(1), int(m.group(2)))] = v
    fail = s.get('FAIL', 0)
    print(f"{name}: decorations {dec}; (i): pairs (D, p^a) {pairs}, NS false in {nsf}; (ii): cases with NS {cases}, P(N_d) > 0 in {pos} (with nonconstant cells: {pos_nc}); by (kind, k): {sorted(pos_k.items())}; FAIL lines: {fail}")
    for k, v in (('decorations', dec), ('pairs', pairs), ('NS false', nsf), ('cases', cases), ('positive', pos), ('positive nonconstant', pos_nc), ('FAIL', fail)): tot[k] = tot.get(k, 0) + v
print("TOTAL:", tot)
import subprocess
print("lines containing FAIL or ABOVE in all outputs:", subprocess.run("grep -l -E 'FAIL|ABOVE' *.out | wc -l", shell=True, capture_output=True, text=True).stdout.strip())
