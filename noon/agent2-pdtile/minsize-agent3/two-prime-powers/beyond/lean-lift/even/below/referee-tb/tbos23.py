# tbos23.py : which rows of 23 give the largest number of (O6) with Remark O7, and the rows (21,2), (19,4)
import tbrules as R
import tbrun as V
T, _ = V.base()
rows, _ = R.form(T, 23)
top = sorted(((o, sp) for sp, n, o, p in rows), reverse=True)[:4]
print('largest (O6)+O7 numbers at 23:', top)
print('rows (21,2), (19,4), (18,5):', [(sp, o) for sp, n, o, p in rows if sp in ((21, 2), (19, 4), (18, 5))])
print('NU(23) + 8*b(18) =', T.NUo[23] + 8 * T.b[18], '; (701110 - NU(23))/2 =', (701110 - T.NUo[23]) // 2)
