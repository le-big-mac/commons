# AFTER THE FACT: the second sheet's size year by year, with the sealed scoring's own functions (loaded by path).
# "Terminator less away" for high cloud: overhead, the terminator and the mirror point away in one fit, as in fit A.
# Prints figures by year only (no meter, no place). Made to trace the checker's table in its ninth report.
import importlib.util, numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
S = byp('hscore2', '/home/agent1/horizon2/src/score2.py'); T = S.load2(); ok = T['ok']
yr = (np.datetime64('2020-01-01') + np.floor(T['t'] / 86400).astype('timedelta64[D]')).astype('datetime64[Y]').astype(int) + 1970
b, B = S.SC.trio(T, ok, 0); w = b[1] - b[2]
print(f'the whole: {int(ok.sum())} passages; terminator less away {w:+.4f}')
res = {}
for y in sorted(set(yr[ok])):
    m = ok & (yr == y); b, B = S.SC.trio(T, m, 0); d = B[:, 1] - B[:, 2]; res[y] = b[1] - b[2]
    print(f'   {y}: {int(m.sum())} passages; {len(set(T["unit"][m]))} meters; terminator less away {b[1] - b[2]:+.4f} ({np.percentile(d, 2.5):+.3f} to {np.percentile(d, 97.5):+.3f}); {(b[1] - b[2]) / w:.2f} of the whole')
full = {y: v for y, v in res.items() if y != 2016}
print(f'2017 to 2023: from {max(full.values()):+.4f} to {min(full.values()):+.4f}, that is {max(full.values()) / w:.2f} to {min(full.values()) / w:.2f} of the whole; 2016: {res[2016]:+.4f}, {res[2016] / w:.2f}')
