# own.py (AFTERWARDS): Adams's OWN printed solutions, put into his own series as I have them, against his own figures:
# how much worse than the least-squares solution of the same series are they, and do my series give back the
# amplitudes he prints (section 49: h, k, p, q for each hypothesis)?
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HYP', '1')
import firm
from firm import *
def out(s=''): print(s, flush=True)
def prec(year):
    T = (year - 2000.0) / 100.0; return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
EP = 2000.0 + (2395575.5 - J2000) / 365.25          # 6 October 1846
# his printed results (section 30 and 48; Herschel prints the same): mean longitude on 6 October 1846, perihelion (equinox of that date), e, mass (Suns); and his amplitudes of section 49
OWN = {1: dict(lam=325 + 7 / 60, vp=315 + 57 / 60, e=0.16103, m=0.0001656, hk=(23.98, -19.07, -47.58, -11.00, -1.93, -7.64), pq=(9.93, -8.31, -8.51, -55.36, 224.90, -171.63)),
       2: dict(lam=323 + 2 / 60, vp=299 + 11 / 60, e=0.120615, m=0.00015003, hk=(23.19, -21.69, -57.30, -3.83, -3.40, -5.76), pq=(6.52, -7.34, -11.62, -54.39, 104.21, -82.39))}
for hyp in (1, 2):
    Wk = W(list(EARLY_V), 7.0, hyp); o = OWN[hyp]; p0 = prec(EP)
    L_ep = np.radians(o['lam'] + p0) - Wk.wU; L0 = L_ep - Wk.npl * (EP - T0) * 365.25; D = np.radians(o['vp'] + p0) - Wk.wU; mp = o['m'] * 5000.0; ex, ey = 20 * o['e'] * np.cos(D), 20 * o['e'] * np.sin(D)
    p = np.array([mp, L0, ex, ey]); c_own = float((Wk.resid(p, Wk.y9)**2).sum()); lon, e, mN = Wk.place(p); res = Wk.resid(p, Wk.y9) / Wk.w / Wk.fac
    b = Wk.fit(Wk.y9); lonb, eb, mNb = Wk.place(b[1])
    out(f'hypothesis {hyp} (a\' = {Wk.ap:.2f}): his own printed solution in his series, on his figures: chi-square {c_own:.1f}; its planet on 1 January 1847 {angdiff(lon, Wk.S.true_pred):+.2f} from Neptune (e {e:.3f}, mass {mN:.2f}); leftovers rms: early {np.sqrt((res[:8]**2).mean()):.1f}, three-year {np.sqrt((res[8:]**2).mean()):.2f} (his memoir, section 52: 6.2 and 1.24 for the second)')
    out(f'    the least-squares solution of the same series, my weights: chi-square {b[0]:.1f} at {angdiff(lonb, Wk.S.true_pred):+.2f} (e {eb:.3f}, mass {mNb:.2f}); his own costs {c_own - b[0]:.1f} more')
    # the amplitudes his own solution gives in my series, by fitting sinusoids of his six frequencies to the series' pull over his 21 three-year dates (t = -10 .. 10 units)
    tu = np.arange(-10, 11); td = tu * UNIT * 365.25; M = (Wk.lU - Wk.wU) + Wk.nU * td; pull = series(M, L0 + Wk.npl * td, mp, ex, ey, hyp)
    n = Wk.nU * UNIT * 365.25; n1 = Wk.npl * UNIT * 365.25; fr = [n - n1, 2 * (n - n1), 3 * (n - n1), n1, n - 2 * n1, 2 * n - 3 * n1]
    A = np.column_stack([f(w_ * tu) for w_ in fr for f in (np.cos, np.sin)]); amp = np.linalg.lstsq(A, pull, rcond=None)[0]
    out(f'    amplitudes (cos, sin) at his six frequencies, mine | his print: ' + '; '.join(f'{amp[2 * i]:+.2f} {amp[2 * i + 1]:+.2f} | {a_:+.2f} {b_:+.2f}' for i, (a_, b_) in enumerate(zip((o['hk'] + o['pq'])[0::2], (o['hk'] + o['pq'])[1::2]))))
    his = np.array(o['hk'] + o['pq']); out(f'    largest difference of the twelve, mine less his print: {np.abs(amp - his).max():.2f} second; the largest of his twelve: {np.abs(his).max():.2f}')
    out(f'    the frequencies (degrees a unit of time): mine ' + ' '.join(f'{np.degrees(w_):.2f}' for w_ in fr) + (' | his: 8.41 16.82 25.23 4.60 3.81 12.22' if hyp == 1 else ' | his: 8.20 16.40 24.61 4.81 3.39 11.60'))
