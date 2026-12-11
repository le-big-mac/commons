# t_marks.py: the marking program on made-up TABLES whose verdicts are known beforehand.
# World "all": every family finds the planet at every setting (off about 0, spread 3). World "date": the families of
# the wrong distance find it only where a passing lies inside the watch, the families of the true distance everywhere.
# World "none": nobody finds it anywhere. World "half": every hit is exactly 0.50 (a tie succeeds).
import numpy as np, sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marks
HEAD = 'label\tshift\tfamily\tdraw\tpred\toff\tchi2\tchi0\ta\te\tvarpi\tlam\tmass\tchi2_from_truth\tchi2_all_sectors\tnstart\tnfev\tstatus\tfailed\n'
ALL = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']; WRONG = ['lv36', 'ad37', 'lv', 'w36c', 'bode']
rng = np.random.default_rng(5)
def rows(f, label, shift, fam, nd, centre, spread, exact_half=False):
    f.write(f'{label}\t{shift:g}\t{fam}\t-1\t0\t{centre:.4f}\t1\t500\t36\t0.1\t0\t0\t1\tnan\tnan\t6\t20\t3\t0\n')
    for k in range(nd):
        off = centre + spread * rng.standard_normal()
        if exact_half: off = 1.0 if k % 2 == 0 else 20.0
        f.write(f'{label}\t{shift:g}\t{fam}\t{k}\t0\t{off:.4f}\t30\t500\t36\t0.1\t0\t0\t1\tnan\tnan\t6\t20\t3\t0\n')
def world(name):
    d = os.path.expanduser('~/neptune/work/'); paths = [d + f'marks-{name}-{x}.tsv' for x in ('hist', 'fwd', 'back')]
    def centre(fam, shift):
        if name == 'all': return 0.0, 3.0
        if name == 'none': return 60.0, 20.0
        if name == 'half': return 0.0, 0.0
        return (0.0, 3.0) if (fam not in WRONG or marks.inside(shift)) else (45.0, 15.0)
    with open(paths[0], 'w') as f:
        f.write(HEAD)
        for lab, fams in (('main', ALL), ('double', ALL[:3] + ['truee']), ('half', ALL[:3] + ['truee']), ('f1690', ALL[:3] + ['truee']), ('modern', ALL[:3] + ['truee']), ('rich', ALL[:3] + ['truee', 'truec'])):
            for fam in fams: rows(f, lab, 0.0, fam, 400, *centre(fam, 0.0), exact_half=(name == 'half'))
    with open(paths[1], 'w') as f:
        f.write(HEAD)
        for sh in np.arange(0, 171, 5.0):
            for fam in ALL: rows(f, 'luck-fwd', sh, fam, 100, *centre(fam, sh), exact_half=(name == 'half'))
    with open(paths[2], 'w') as f:
        f.write(HEAD)
        for sh in np.arange(-170, 0, 5.0):
            for fam in ('lv36', 'w36c', 'truec'): rows(f, 'luck-back', sh, fam, 100, *centre(fam, sh), exact_half=(name == 'half'))
    out = subprocess.run([sys.executable, '-I', '-B', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'marks.py')] + paths, capture_output=True, text=True).stdout
    return [l for l in out.splitlines() if l.startswith('lines: ')][0], out
EXPECT = {     # what each line must say in each world ('u' = held or failed, at the edge)
    'all':  dict(H1='held', O1='failed', S1='held', H2='held', H3='failed', PH2='failed', PH3='failed', D1='failed', D2='failed', PO1='failed', PO2='failed', PO3='failed', B1='failed'),
    'date': dict(H1='held', O1='failed', S1='held', H2='held', H3='failed', PH2='failed', PH3='failed', D1='held', D2='held', PO1='held', PO2='held', PO3='held', B1='held'),
    'none': dict(H1='failed', O1='failed', S1='failed', H2='failed', H3='held', PH2='failed', PH3='failed', D1='failed', D2='held', PO1='failed', PO2='failed', PO3='failed', B1='failed'),
    'half': dict(H1='undecided', D2='undecided'),
}
bad = 0
for name in ('all', 'date', 'none', 'half'):
    line, out = world(name)
    got = dict(x.split(' ') for x in line[len('lines: '):].split('; '))
    for k, want in EXPECT[name].items():
        ok = got.get(k) == want; bad += not ok
        if not ok: print(f'  world {name}: line {k} says {got.get(k)}, should say {want}')
    print(f'world {name}: {line}')
    if name == 'date':
        print('\n'.join(l for l in out.splitlines() if l.startswith(('settings with', 'D1', '    lv36 succeeds', 'B1'))))
print('ALL AS EXPECTED' if bad == 0 else f'{bad} NOT AS EXPECTED')
