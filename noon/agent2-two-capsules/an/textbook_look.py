"""textbook_look.py : a look, not a sheet.  The FAA's textbook chapter (who-knows report, Q4) shows three vehicles entering at 8,000 m/s and
45 degrees and says their greatest deceleration is the same; its table gives their ballistic coefficients as 333 (a sphere), 4,543 (a cone)
and 3,266 kg/m^2 (a blunted cone).  The same three by my program, from 120 km, in the 1976 standard atmosphere and in the even one."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
for air, rho in (('standard', E.std76), ('even', E.exponential(1.225, 7200.0))):
    g = []; hh = []
    for name, B in (('sphere', 333.0), ('blunted_cone', 3266.0), ('cone', 4543.0)):
        r = E.fly(8000.0, 45.0, B, rho=rho); g.append(r['peak']); hh.append(r['h_peak'] / 1000); print('FIG %s_%s_g %.7f   at %.3f km, the standard temperature there %.2f K; it ended at: %s with %.0f m/s' % (air, name, r['peak'], r['h_peak'] / 1000, E.std76_T(r['h_peak']), r['why'], r['v_end']))
    print('FIG %s_spread_pct %.7f   (the greatest of the three over the smallest, less one, in 100)' % (air, 100 * (max(g) / min(g) - 1)))
    print('FIG %s_h_lo %.7f\nFIG %s_h_hi %.7f   (the lowest and the highest of the three worst moments, km)' % (air, min(hh), air, max(hh)))
