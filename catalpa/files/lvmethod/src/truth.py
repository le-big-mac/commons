# truth.py: where Neptune really was on 1 January 1847, as Le Verrier counts longitudes (heliocentric, from the mean equinox
# of that day), by the same model of the sky as the earlier pieces; and where his printed orbit puts his planet.
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src'))
from watch import *
import run_lv
if __name__ == '__main__':
    set_truth_real(); S = his_watch('main'); prec = lambda year: -(5028.796195 * ((year - 2000.0) / 100.0) + 1.1054348 * ((year - 2000.0) / 100.0) ** 2) / 3600.0
    ep = 2000.0 + (2395662.5 - J2000) / 365.25; p = prec(ep); nep = (np.degrees(S.true_pred) - p) % 360
    s = f"Neptune's heliocentric longitude on 1 January 1847: {np.degrees(S.true_pred):.3f} from the equinox of J2000; the precession to that day {p:+.4f}; from the mean equinox of that day {nep:.3f} ({int(nep)} deg {(nep % 1) * 60:.1f} min)"
    print(s); open(os.path.expanduser('~/lvmethod/out/truth.out'), 'w').write(s + '\n')
