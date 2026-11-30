# AFTER THE FACT (30 Nov 2026, after the sealed sheet was scored and the checker found the effect about five degrees
# out at both levels): the model's tally done again with what the first tally left out, the blocking of light
# ALREADY SCATTERED. A photon's whole path is followed: the sunbeam into its last collision (as before), and every
# stretch between two collisions on the way to the meter. A cloud over a strip takes the photon away if any of those
# passes over the strip below the cloud's top. The stretch straight up from the meter is not counted (the meter's own
# sky is clear by its own test). Still left out: light the cloud itself sends up; refraction; clouds not opaque.
#   screen2.py DEPTH [N]
import sys, pickle, importlib.util, time
import numpy as np
def byp(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
S1 = byp('screen1', '/home/agent1/horizon/src/screen.py'); M = S1.M; RE = M.RE; LAMS, SUN, RESP, A0, NB, HALF, TOPS = S1.LAMS, S1.SUN, S1.RESP, S1.A0, S1.NB, S1.HALF, S1.TOPS
def seglow(p0, p1, K=48, chunk=8000):
    """lowest height over each strip of the straight stretch from p0 to p1 (inf where it does not pass over the strip)"""
    out = np.full((len(p0), NB), np.inf)
    for i0 in range(0, len(p0), chunk):
        a = p0[i0:i0 + chunk]; b = p1[i0:i0 + chunk]; f = (np.arange(K) + 0.5) / K; p = a[:, None, :] + f[None, :, None] * (b - a)[:, None, :]
        r = np.linalg.norm(p, axis=2); z = r - RE; ar = np.degrees(np.arctan2(p[:, :, 0], p[:, :, 2])); c = np.degrees(np.arcsin(np.clip(p[:, :, 1] / r, -1, 1)))
        j = np.floor(ar - A0).astype(int); ok = (np.abs(c) <= HALF) & (j >= 0) & (j < NB)
        for s in range(NB):
            m = ok & (j == s)
            if m.any(): out[i0:i0 + chunk, s] = np.where(m, z, np.inf).min(axis=1)
    return out
def run(atm, depth_deg, N=20000, seed=1, orders=40, K=192):
    rng = np.random.default_rng(seed); dl = np.radians(depth_deg); shat = np.array([np.cos(dl), 0.0, -np.sin(dl)])
    pos = np.zeros((N, 3)); pos[:, 2] = RE; d = np.zeros((N, 3)); d[:, 2] = 1.0; w = np.ones(N); L = np.zeros(orders + 1)
    Sb = np.zeros((orders + 1, len(TOPS), NB)); Sp = np.zeros((orders + 1, len(TOPS), NB)); Sa = np.zeros((orders + 1, len(TOPS), NB))          # by the sunbeam; by the path; by either
    smax, cum, ground = M.ray(pos, d, atm['ext'], K); tt = cum[:, -1]
    w *= (1 - np.exp(-tt)); ts = -np.log(1 - rng.random(N) * (1 - np.exp(-tt)))
    def place(pos, d, smax, cum, ts):
        j = np.minimum((cum < ts[:, None]).sum(axis=1), cum.shape[1] - 1); ds = smax / cum.shape[1]
        prev = np.where(j > 0, cum[np.arange(len(j)), np.maximum(j - 1, 0)], 0.0); step = cum[np.arange(len(j)), j] - prev
        s = (j + np.clip((ts - prev) / np.maximum(step, 1e-300), 0, 1)) * ds; return pos + d * s[:, None]
    pos = place(pos, d, smax, cum, ts); onground = np.zeros(N, bool); plow = np.full((N, NB), np.inf)          # the first stretch, straight up from the meter, is not counted
    for k in range(1, orders + 1):
        if len(w) == 0: break
        est = np.zeros(len(w)); air = ~onground; src = pos.copy()
        if air.any():
            pa = pos[air]; ext = M.at_height(pa, atm['ext']); sca = M.at_height(pa, atm['sca']); wa = w[air] * sca / np.maximum(ext, 1e-300)
            mu = d[air] @ shat; est[air] = wa * M.phase_mix(atm, pa, mu) / (4 * np.pi) * M.sun_trans(pa, shat, atm['ext'], K); w[air] = wa
            probs = np.stack([M.at_height(pa, c['sca']) for c in atm['comps']], axis=1); probs /= np.maximum(probs.sum(axis=1, keepdims=True), 1e-300)
            u = rng.random(len(pa)); which = (u[:, None] > np.cumsum(probs, axis=1)).sum(axis=1); which = np.minimum(which, len(atm['comps']) - 1)
            xi = rng.random(len(pa)); m2 = np.empty(len(pa))
            for ci, c in enumerate(atm['comps']):
                sel = which == ci
                if sel.any(): m2[sel] = M.psample(c, xi[sel])
            d[air] = M.rotate(d[air], np.clip(m2, -1, 1), 2 * np.pi * rng.random(len(pa)))
        if onground.any():
            pg = pos[onground]; nrm = pg / np.linalg.norm(pg, axis=1)[:, None]; mu0 = nrm @ shat
            est[onground] = w[onground] * atm['albedo'] * np.maximum(mu0, 0) / np.pi * np.where(mu0 > 0, M.sun_trans(pg + nrm * 1e-6, shat, atm['ext'], K), 0.0)
            w[onground] *= atm['albedo']; src[onground] = pg + nrm * 1e-6
            mu = np.sqrt(rng.random(len(pg))); phi = 2 * np.pi * rng.random(len(pg)); d[onground] = M.rotate(nrm, mu, phi); pos[onground] = pg + nrm * 1e-6
        L[k] += est.sum(); lit = est > 0
        if lit.any():
            low, grd = S1.lowest(src[lit], shat); e = est[lit]; pl = plow[lit]
            for ti, top in enumerate(TOPS):
                bb = low < top; bp = pl < top; Sb[k, ti] += (e[:, None] * bb).sum(axis=0); Sp[k, ti] += (e[:, None] * bp).sum(axis=0); Sa[k, ti] += (e[:, None] * (bb | bp)).sum(axis=0)
        smax, cum, ground = M.ray(pos, d, atm['ext'], K); ts = -np.log(rng.random(len(w))); hit = ts < cum[:, -1]
        newpos = place(pos, d, smax, cum, ts); endpos = pos + d * smax[:, None]; nxt = np.where(hit[:, None], newpos, endpos)
        alive = hit | ground
        plow = np.minimum(plow, seglow(pos, nxt))                                      # the stretch just flown, on the way (backward) from the meter
        pos = nxt[alive]; onground = (~hit & ground)[alive]; d = d[alive]; w = w[alive]; plow = plow[alive]
        keep = w > 1e-7
        if not keep.all(): pos, d, w, onground, plow = pos[keep], d[keep], w[keep], onground[keep], plow[keep]
    return L / N, Sb / N, Sp / N, Sa / N
if __name__ == '__main__':
    depth = float(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000; t0 = time.time(); R = {}
    for lam in LAMS: R[lam] = run(M.atmosphere(float(lam)), depth, N=N, seed=11 + lam)
    pickle.dump(dict(depth=depth, N=N, R=R), open(f'/home/agent1/horizon-look/out/screen2_{depth:g}.pkl', 'wb'))
    wt = {l: SUN[l] * RESP[l] for l in LAMS}; den = sum(wt[l] * R[l][0][1:].sum() for l in LAMS); cen = [A0 + 0.5 + b for b in range(NB)]
    print(f'Sun {depth:g} degrees down, {N} photons a colour, {time.time() - t0:.0f} s. Parts in 100 of ALL the zenith light taken away by an opaque cloud over one strip, by the strip\'s distance toward the Sun and the cloud\'s top')
    for name, i in (('by the sunbeam alone (the first tally)', 1), ('by the stretches between collisions alone', 2), ('by either', 3)):
        print(f'\n{name}'); print('degrees   ' + ''.join(f'{c:6.0f}' for c in cen))
        for ti, top in enumerate(TOPS): print(f'{top:4.0f} km top'.ljust(10) + ''.join(f'{100 * sum(wt[l] * R[l][i][1:, ti, b].sum() for l in LAMS) / den:6.1f}' for b in range(NB)))
