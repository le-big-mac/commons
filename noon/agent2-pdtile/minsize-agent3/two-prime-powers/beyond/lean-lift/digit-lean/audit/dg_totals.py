# Sums the counters of the run outputs (lines "key   number"); a key that a run does not print is 0 there.
import sys, re

def read(path):
    d = {}
    for line in open(path):
        m = re.match(r'^(\S.*?)\s{2,}(\d+)\s*$', line.rstrip('\n'))
        if m and not line.startswith(('first', 'largest', 'exhaustive', 'random', 'rand', 'built', 'even', 'hc ')):
            d[m.group(1).strip()] = int(m.group(2))
    return d

groups = {
    'S123: exhaustive 0..11 (t123_exh12.out)': ['t123_exh12.out'],
    'S123: exhaustive 0..9, a subset of the families of the line above (t123_exh.out)': ['t123_exh.out'],
    'S123: random seed 5 (t123_rand5.out)': ['t123_rand5.out'],
    'S123: random seed 7 (t123_rand7.out)': ['t123_rand7.out'],
    'S123: ALL but the subset run': ['t123_exh12.out', 't123_rand5.out', 't123_rand7.out'],
    'S4: exhaustive, n\' odd (t4_exh.out)': ['t4_exh.out'],
    'S4: built, seed 21 (t4_built21.out)': ['t4_built21.out'],
    'S4: random seed 22 (t4_rand22.out)': ['t4_rand22.out'],
    'S4: random seed 23 (t4_rand23.out)': ['t4_rand23.out'],
    'S4: ALL with n\' odd': ['t4_exh.out', 't4_built21.out', 't4_rand22.out', 't4_rand23.out'],
    'S4: n\' EVEN, random seed 25 (t4_even25.out)': ['t4_even25.out'],
    'S4: n\' EVEN, exhaustive (t4_exheven.out)': ['t4_exheven.out'],
    'S4: ALL with n\' EVEN': ['t4_even25.out', 't4_exheven.out'],
    'S4: hypothesis dropped, random seed 24 (t4_nohc24.out)': ['t4_nohc24.out'],
}
zero_keys_123 = ['S1_FAIL', 'S2_FAIL', 'S3_FAIL', 'S3x_m0_FAIL', 'S3x_d0_FAIL', 'S3x_m0_d0_FAIL', 'longdiv_MISMATCH']
zero_keys_4 = ['FAIL', 'T4>T2 (should never be)', 'bridge_MISMATCH', 'Vdown_fails(twist at digit j-1)',
               'Vdown_not_trivial (should never be)', 'T2>T4_with_digit_j_constant (should never be)',
               'j>=K_but_T1!=T3 (should never be)']
for name, files in groups.items():
    tot = {}
    missing = False
    for f in files:
        try:
            d = read(f)
        except FileNotFoundError:
            missing = True
            continue
        for k, v in d.items():
            tot[k] = tot.get(k, 0) + v
    print('=====', name, '(a file is missing)' if missing else '')
    zs = zero_keys_123 if name.startswith('S123') else zero_keys_4
    if 'hypothesis dropped' in name:
        zs = []
    for k in zs:
        tot.setdefault(k, 0)
    for k in sorted(tot):
        print('  %-52s %d' % (k, tot[k]))
