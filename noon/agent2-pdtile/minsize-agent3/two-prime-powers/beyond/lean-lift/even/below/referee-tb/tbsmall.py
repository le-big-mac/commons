# tbsmall.py : the largest rows by R's Statement 4 alone at 18, 20, 22, 24 with the numbers of T24's "Given" (exact b below)
import tbrules as R
import tbrun as V
T, oslog = V.base()
for m in (12, 14, 16, 18, 20, 22, 24):
    rows, took = R.form(T, m)
    rows.sort(key=lambda t: -t[1])
    print(m, 'Z', R.Z(m), 'NP', T.NP[m], 'exact/joined O:', T.b[m] - R.Z(m), '| top rows by the Rules:',
          [(sp, n, p['rule'], p.get('by')) for sp, n, _, p in rows[:6]])
    print('    max total', R.Z(m) + rows[0][1], 'took max b:', max(r for k, r in took if k == 'b'))
