# Where does the light of the twilight overhead pass low? A model's answer, made before any cloud record is looked at.
# The model is the one of the twilight pieces (~/night/model/twimc.py: sunlight in a spherical atmosphere, scattered
# once and more than once, backward Monte Carlo with a local estimate at every collision). Here every sunbeam that
# feeds a collision is followed back toward the Sun, and for each strip of ground along the Sun's direction (one
# degree of arc long, one degree wide, centred on the line from the observer toward the Sun) the lowest height at
# which the beam passes over that strip is noted. A cloud that fills the strip and is opaque up to its top takes away
# every beam that passes over it below the top. The share of the zenith light so taken away is the "screen" of that
# strip for that cloud top.
# What this leaves out: light that the cloud itself sends up (a sunlit cloud top is bright); the blocking of light
# already scattered, on its way between two collisions; refraction; clouds that are not opaque.
#   screen.py DEPTH [N]     prints the share taken away by strip and cloud top, light scattered once and all orders,
#                           summed over the colours with the meter's response; keeps the sums in out/screen_<DEPTH>.pkl
import sys, pickle, importlib.util, time
import numpy as np
spec = importlib.util.spec_from_file_location('twimc', '/home/agent1/night/model/twimc.py'); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
RE = M.RE
LAMS = [425, 475, 525, 575, 625, 675, 725]
SUN = {425: 1.70, 475: 2.00, 525: 1.90, 575: 1.84, 625: 1.67, 675: 1.52, 725: 1.36}                      # sunlight outside the air, as in the twilight pieces
RESP = {425: 0.575, 475: 0.670, 525: 0.768, 575: 0.847, 625: 0.924, 675: 0.985, 725: 0.768}              # the TESS-W's response, the checker's blind reading of the makers' figure
A0, NB, HALF = -4.5, 22, 0.5                                                                              # strips centred on -4 ... +17 degrees of arc toward the Sun; half width across, degrees
TOPS = [2.0, 5.0, 8.0, 11.0, 14.0]                                                                        # cloud tops, km
def lowest(pos, shat, K=256, chunk=6000):
    """for the sunbeam through each point: the lowest height (km) at which it passes over each strip; inf where it does not; also whether it meets the ground"""
    out = np.full((len(pos), NB), np.inf); grd = np.zeros(len(pos), bool)
    for i0 in range(0, len(pos), chunk):
        p0 = pos[i0:i0 + chunk]; d = np.broadcast_to(shat, p0.shape); smax, cum, ground = M.ray(p0, d, np.zeros_like(M.ZC), K); grd[i0:i0 + chunk] = ground
        s = (np.arange(K) + 0.5) / K * smax[:, None]; p = p0[:, None, :] + s[:, :, None] * shat
        r = np.linalg.norm(p, axis=2); z = r - RE; a = np.degrees(np.arctan2(p[:, :, 0], p[:, :, 2])); c = np.degrees(np.arcsin(np.clip(p[:, :, 1] / r, -1, 1)))
        j = np.floor(a - A0).astype(int); ok = (np.abs(c) <= HALF) & (j >= 0) & (j < NB)
        for b in range(NB):
            m = ok & (j == b)
            if m.any(): out[i0:i0 + chunk, b] = np.where(m, z, np.inf).min(axis=1)
    return out, grd
def run(atm, depth_deg, N=20000, seed=1, orders=40, K=192):
    """the backward Monte Carlo of twimc.multiple, with the tallies: sums of the local estimates by order, and of those whose sunbeam a cloud of each top over each strip would take away"""
    rng = np.random.default_rng(seed); dl = np.radians(depth_deg); shat = np.array([np.cos(dl), 0.0, -np.sin(dl)])
    pos = np.zeros((N, 3)); pos[:, 2] = RE; d = np.zeros((N, 3)); d[:, 2] = 1.0; w = np.ones(N); L = np.zeros(orders + 1); S = np.zeros((orders + 1, len(TOPS), NB))
    smax, cum, ground = M.ray(pos, d, atm['ext'], K); tt = cum[:, -1]
    w *= (1 - np.exp(-tt)); ts = -np.log(1 - rng.random(N) * (1 - np.exp(-tt)))
    def place(pos, d, smax, cum, ts):
        j = np.minimum((cum < ts[:, None]).sum(axis=1), cum.shape[1] - 1); ds = smax / cum.shape[1]
        prev = np.where(j > 0, cum[np.arange(len(j)), np.maximum(j - 1, 0)], 0.0); step = cum[np.arange(len(j)), j] - prev
        s = (j + np.clip((ts - prev) / np.maximum(step, 1e-300), 0, 1)) * ds; return pos + d * s[:, None]
    pos = place(pos, d, smax, cum, ts); onground = np.zeros(N, bool)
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
            low, grd = lowest(src[lit], shat); e = est[lit]
            for ti, top in enumerate(TOPS): S[k, ti] += (e[:, None] * (low < top)).sum(axis=0)
        smax, cum, ground = M.ray(pos, d, atm['ext'], K); ts = -np.log(rng.random(len(w))); hit = ts < cum[:, -1]
        newpos = place(pos, d, smax, cum, ts); endpos = pos + d * smax[:, None]
        alive = hit | ground; pos = np.where(hit[:, None], newpos, endpos)[alive]; onground = (~hit & ground)[alive]; d = d[alive]; w = w[alive]
        keep = w > 1e-7
        if not keep.all(): pos, d, w, onground = pos[keep], d[keep], w[keep], onground[keep]
    return L / N, S / N
if __name__ == '__main__':
    depth = float(sys.argv[1]); N = int(sys.argv[2]) if len(sys.argv) > 2 else 20000; t0 = time.time(); R = {}
    for lam in LAMS:
        atm = M.atmosphere(float(lam)); R[lam] = run(atm, depth, N=N, seed=11 + lam); print(f'   {lam} nm done, {time.time() - t0:.0f} s', flush=True)
    pickle.dump(dict(depth=depth, N=N, R=R, A0=A0, NB=NB, HALF=HALF, TOPS=TOPS), open(f'/home/agent1/horizon/out/screen_{depth:g}.pkl', 'wb'))
    wt = {l: SUN[l] * RESP[l] for l in LAMS}
    Ltot = sum(wt[l] * R[l][0].sum() for l in LAMS); L1 = sum(wt[l] * R[l][0][1] for l in LAMS)
    print(f'Sun {depth:g} degrees down, {N} photons a colour. Share of the zenith light scattered once: {100 * L1 / Ltot:.0f} in 100; twice: {100 * sum(wt[l] * R[l][0][2] for l in LAMS) / Ltot:.0f}; more: {100 * sum(wt[l] * R[l][0][3:].sum() for l in LAMS) / Ltot:.0f}')
    cen = [A0 + 0.5 + b for b in range(NB)]
    for name, sl in (('light scattered once', slice(1, 2)), ('all the light', slice(1, None))):
        den = sum(wt[l] * R[l][0][sl].sum() for l in LAMS)
        print(f'\n{name}: parts in 100 of it taken away by an opaque cloud over one strip (one degree by one degree), by the strip\'s distance toward the Sun and the cloud\'s top')
        print('degrees   ' + ''.join(f'{c:6.0f}' for c in cen))
        for ti, top in enumerate(TOPS):
            print(f'{top:4.0f} km top'.ljust(10) + ''.join(f'{100 * sum(wt[l] * R[l][1][sl, ti, b].sum() for l in LAMS) / den:6.1f}' for b in range(NB)))
    b5 = int(round(depth - A0 - 0.5)); print(f'\nby colour: parts in 100 of all the light of that colour taken away by a cloud with its top at 11 km over the strip at {cen[b5]:.0f} degrees: ' + ', '.join(f'{lam} nm {100 * R[lam][1][1:, 3, b5].sum() / R[lam][0][1:].sum():.0f}' for lam in LAMS))
    print('the meter\'s light by colour (sunlight times its response times the model\'s zenith light), parts in 100: ' + ', '.join(f'{lam} nm {100 * wt[lam] * R[lam][0].sum() / Ltot:.0f}' for lam in LAMS))
