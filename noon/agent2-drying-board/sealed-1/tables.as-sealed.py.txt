"""tables.py PAPER.txt -- the two tables of Xiang, Peralta and Peszlen (2012), read by program from the text that pdftotext -layout makes of
the paper (never typed), and checked against the averages that the paper prints under each column.  Also the two boards of Mitchell
(2016), Table 2, which are few enough to type and are typed here.

Table 1 (flat-sawn, 20 pieces): R (mm, pith to the board's middle), theta (degrees, between the board's lower edge and the line from the
pith to its middle), green thickness and width (mm); thickness shrinkage (%): model, uncoated, bark-side coated, pith-side coated; width
shrinkage (%): the same four; the model's radius of curvature (mm); the ratio of radii, model to real, for the three treatments.
Table 2 (quarter-sawn, 20 pieces): the same without the radii."""
import re, sys

NUM = re.compile(r'-?\d+\.\d+|-?\d+')
F_COLS = ['R', 'theta', 'T', 'W', 'th_model', 'th_unc', 'th_bark', 'th_pith', 'w_model', 'w_unc', 'w_bark', 'w_pith', 'rad_model', 'ratio_unc', 'ratio_bark', 'ratio_pith']
Q_COLS = ['R', 'theta', 'T', 'W', 'th_model', 'th_unc', 'th_upper', 'th_bottom', 'w_model', 'w_unc', 'w_upper', 'w_bottom']
F_AVG = dict(th_model=5.76, th_unc=8.25, th_bark=8.75, th_pith=8.93, w_model=7.91, w_unc=11.73, w_bark=12.90, w_pith=11.89, rad_model=363.17, ratio_unc=1.85, ratio_bark=4.21)
Q_AVG = dict(th_model=7.38, th_unc=14.03, th_upper=14.83, th_bottom=15.19, w_model=4.94, w_unc=7.33, w_upper=7.76, w_bottom=7.97)

def xiang(path):
    F, Q = [], []
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'\s*([FQ])(\d)([A-D])\s+(.*)$', line)
        if not m: continue
        nums = [float(x) for x in NUM.findall(m.group(4))]
        cols = F_COLS if m.group(1) == 'F' else Q_COLS
        assert len(nums) == len(cols), (line.strip()[:40], len(nums))
        row = dict(zip(cols, nums)); row['name'] = m.group(1) + m.group(2) + m.group(3); row['board'] = m.group(1) + m.group(2)
        (F if m.group(1) == 'F' else Q).append(row)
    assert len(F) == 20 and len(Q) == 20, (len(F), len(Q))
    assert len({r['name'] for r in F}) == 20 and len({r['name'] for r in Q}) == 20
    # the averages the paper prints: fifteen columns agree with their rows; the four thickness columns of Table 1 do NOT (the paper prints
    # 5.76, 8.25, 8.75, 8.93 under rows whose means are 5.83, 8.58, 9.22, 9.31), though the rows are in the page's picture as they are in
    # its text (I held those four columns against the picture, 3 December 2026).  The last column of Table 1 (pith-side coated) has
    # minus signs in the picture that the text has lost: it is dropped here and never used.
    worst, off = 0.0, {}
    for tab, rows, avg in (('F', F, F_AVG), ('Q', Q, Q_AVG)):
        for c, a in avg.items():
            mean = sum(r[c] for r in rows) / 20
            if tab == 'F' and c.startswith('th_'): off[c] = (round(mean, 3), a); assert 0.05 < mean - a < 0.5, (c, mean, a); continue
            worst = max(worst, abs(mean - a)); assert abs(mean - a) < 0.0151, ('the column %s has mean %.3f where the paper prints %.2f' % (c, mean, a))
    for r in F: del r['ratio_pith']
    assert all(r['ratio_unc'] > 0 for r in F)
    return F, Q, worst, off

# Mitchell (2016), Table 2: southern red oak (radial 4.7, tangential 11.3), green 30% to 7%; inches; the board's middle at (x, y) from the pith
MITCHELL = [
    dict(name='bastard-sawn', W=10.0, T=1.0, cx=6.0, cy=7.0, width=9.34, thickness=0.94, cup=0.197, planed=0.731, width_pct=6.64, thickness_pct=5.57),
    dict(name='flat-sawn', W=10.0, T=1.0, cx=0.0, cy=14.0, width=9.15, thickness=0.96, cup=0.082, planed=0.876, width_pct=8.48, thickness_pct=3.84),
]
OAK = (4.7, 11.3)        # southern red oak, per cent from green to oven-dry: radial, tangential (the Wood Handbook's table, as both papers use it)

if __name__ == '__main__':
    F, Q, worst, off = xiang(sys.argv[1])
    print('TABLES: 20 flat-sawn and 20 quarter-sawn pieces read; %d column means within %.3f of the averages the paper prints; %d do not agree with them: %s'
          % (len(F_AVG) + len(Q_AVG) - len(off), worst, len(off), '; '.join('%s rows %.2f, printed %.2f' % (c, m, a) for c, (m, a) in sorted(off.items()))))
