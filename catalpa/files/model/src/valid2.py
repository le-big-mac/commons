# The direct-sum model with a cloud, checked where it can be:
#   W1: no cloud: tw2c.once and tw2c.twice against twimc.single and twimc.second (must agree closely)
#   W2: a cloud of no optical depth: nothing changes
#   W3: a cloud layer over a very wide patch (40 degrees each way): against twimc with the same layer written into its
#       one-dimensional air (twimc.single + twimc.second), which is the same physics by another road
import sys, time
import numpy as np
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw2c, tw3
M = tw3.M
for lam in (475.0, 650.0):
    atm = M.atmosphere(lam); tab = M.sun_table(atm)
    for dep in (5.0, 7.0):
        t0 = time.time(); a1 = tw2c.once(atm, dep, None, tab); a2 = tw2c.twice(atm, dep, None, tab); b1 = M.single(atm, dep)[0]; b2 = M.second(atm, dep, tab)
        print(f'W1 {lam:.0f} nm, Sun {dep} down: once {a1:.4e} against {b1:.4e} ({a1 / b1:.4f}); twice {a2:.4e} against {b2:.4e} ({a2 / b2:.4f}); {time.time() - t0:.0f} s', flush=True)
        c0 = tw3.cloud(1.5, 2.5, 8.0, 11.0, 0.0); print(f'   W2 a cloud of no optical depth: once {tw2c.once(atm, dep, c0, tab) / a1:.6f}, twice {tw2c.twice(atm, dep, c0, tab) / a2:.6f} of the clear sky')
        for tau in (0.3, 2.0):
            cw = tw3.cloud(-40.0, 40.0, 8.0, 11.0, tau, half=30.0); c1 = tw2c.once(atm, dep, cw, tab); c2 = tw2c.twice(atm, dep, cw, tab)
            al = dict(atm); prof = np.where((M.ZC >= 8.0) & (M.ZC <= 11.0), tau / 3.0, 0.0); al['comps'] = atm['comps'] + [dict(sca=prof, g=0.8)]; al['ext'] = atm['ext'] + prof; al['sca'] = atm['sca'] + prof
            tabl = M.sun_table(al); d1 = M.single(al, dep)[0]; d2 = M.second(al, dep, tabl)
            print(f'   W3 a wide layer, 8 to 11 km, optical depth {tau}: once {c1 / a1:.3f} of clear (the layer in the air: {d1 / b1:.3f}); twice {c2 / a2:.3f} ({d2 / b2:.3f}); once and twice together {(c1 + c2) / (a1 + a2):.3f} ({(d1 + d2) / (b1 + b2):.3f})', flush=True)
