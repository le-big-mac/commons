# Twilight overhead with a cloud that is a real layer in one place: it stops light and it scatters light.
# The air is that of the twilight model of the earlier pieces (~/night/model/twimc.py: a spherical atmosphere, light
# scattered once and more than once, backward Monte Carlo with a local estimate at every collision). Added here: a
# CLOUD, a slab between two heights over a patch of ground set out along the Sun's direction (arc a0 ... a1 degrees
# from the meter, + toward the Sun; half-width across that direction; vertical optical depth tau, the same at every
# colour; scattering by a Henyey-Greenstein phase function g; nothing absorbed). Photons are followed backward from
# the meter looking straight up. Every photon has its own stream of random numbers, so a run with the cloud and a run
# without it follow the same paths wherever the cloud is not met, and their difference is far steadier than either.
#   zenith(atm, depth, cloud=None, N, seed)   -> the zenith radiance by order of scattering (sums over N photons)
import sys, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('twimc', '/home/agent1/night/model/twimc.py'); M = importlib.util.module_from_spec(spec); sys.modules['twimc'] = M; spec.loader.exec_module(M)
RE, RT, ZC = M.RE, M.RT, M.ZC
def cloud(a0, a1, zb, zt, tau, half=1.5, g=0.8):
    return dict(a0=a0, a1=a1, zb=zb, zt=zt, half=half, g=g, beta=tau / (zt - zb), tau=tau)
def inside(c, p):
    """which points (..., 3) lie in the cloud"""
    r = np.sqrt((p * p).sum(axis=-1)); z = r - RE; m = (z >= c['zb']) & (z <= c['zt'])
    if not m.any(): return m
    a = np.degrees(np.arctan2(p[..., 0], p[..., 2])); m &= (a >= c['a0']) & (a < c['a1'])
    if c['half'] < 90: m &= np.abs(np.degrees(np.arcsin(np.clip(p[..., 1] / r, -1, 1)))) <= c['half']
    return m
def ray(pos, d, ext, c=None, K=256, chunk=5000):
    """as twimc.ray, with the cloud's extinction added along the way"""
    n = len(pos); smax = np.empty(n); cum = np.empty((n, K)); ground = np.empty(n, bool); f = (np.arange(K) + 0.5) / K
    for i in range(0, n, chunk):
        p0 = pos[i:i + chunk]; dd = d[i:i + chunk]; r0 = np.sqrt((p0 * p0).sum(axis=1)); pd = (p0 * dd).sum(axis=1); b2 = np.maximum(r0 * r0 - pd * pd, 0.0)
        g = (pd < 0) & (b2 < RE * RE); sm = np.maximum(np.where(g, -pd - np.sqrt(np.maximum(RE * RE - b2, 0.0)), -pd + np.sqrt(np.maximum(RT * RT - b2, 0.0))), 0.0)
        s = f[None, :] * sm[:, None]; z = np.sqrt(r0[:, None] ** 2 + 2 * s * pd[:, None] + s * s) - RE; e = np.interp(z, ZC, ext, left=ext[0], right=0.0)
        if c is not None:
            zm = (z >= c['zb']) & (z <= c['zt'])
            if zm.any():
                rows = np.where(zm.any(axis=1))[0]; p = p0[rows][:, None, :] + s[rows][:, :, None] * dd[rows][:, None, :]; e[rows] += c['beta'] * inside(c, p)
        smax[i:i + chunk] = sm; cum[i:i + chunk] = np.cumsum(e * (sm[:, None] / K), axis=1); ground[i:i + chunk] = g
    return smax, cum, ground
def sun_trans(pos, shat, ext, c=None, K=256):
    d = np.broadcast_to(shat, pos.shape); smax, cum, ground = ray(pos, d, ext, c, K); return np.where(ground, 0.0, np.exp(-cum[:, -1]))
def zenith(atm, depth_deg, c=None, N=20000, seed=1, orders=30, K=256):
    dl = np.radians(depth_deg); shat = np.array([np.cos(dl), 0.0, -np.sin(dl)]); rng = np.random.default_rng(seed); U = rng.random((N, orders + 1, 4))          # each photon's own numbers
    ident = np.arange(N); pos = np.zeros((N, 3)); pos[:, 2] = RE; d = np.zeros((N, 3)); d[:, 2] = 1.0; w = np.ones(N); L = np.zeros(orders + 1); comps = atm['comps']
    def place(pos, d, smax, cum, ts):
        j = np.minimum((cum < ts[:, None]).sum(axis=1), cum.shape[1] - 1); ds = smax / cum.shape[1]; ar = np.arange(len(j))
        prev = np.where(j > 0, cum[ar, np.maximum(j - 1, 0)], 0.0); step = cum[ar, j] - prev; return pos + d * ((j + np.clip((ts - prev) / np.maximum(step, 1e-300), 0, 1)) * ds)[:, None]
    # the first collision, on the line straight up from the meter: taken evenly in height (not where the air is densest,
    # which is in the Earth's shadow), each photon weighted by the chance of a collision there
    smax, cum, ground = ray(pos, d, atm['ext'], c, K); ds = smax / K; x = U[ident, 0, 0] * K; j = np.minimum(x.astype(int), K - 1); fr = x - j; ar = np.arange(N)
    prev = np.where(j > 0, cum[ar, np.maximum(j - 1, 0)], 0.0); step = cum[ar, j] - prev; w *= (step / ds) * np.exp(-(prev + fr * step)) * smax
    pos = pos + d * ((j + fr) * ds)[:, None]; onground = np.zeros(N, bool)
    for k in range(1, orders + 1):
        if len(w) == 0: break
        est = np.zeros(len(w)); air = ~onground; u = U[ident, k]
        if air.any():
            pa = pos[air]; inc = inside(c, pa) if c is not None else np.zeros(len(pa), bool); bc = c['beta'] * inc if c is not None else 0.0
            ext = M.at_height(pa, atm['ext']) + bc; sc = [M.at_height(pa, q['sca']) for q in comps] + ([bc] if c is not None else []); sca = sum(sc)
            wa = w[air] * sca / np.maximum(ext, 1e-300); mu = d[air] @ shat
            ph = sum(s_ * M.pcomp(q, mu) for s_, q in zip(sc, comps)) + (bc * M.pHG(c['g'], mu) if c is not None else 0.0); ph = np.where(sca > 0, ph / np.maximum(sca, 1e-300), 0.0)
            est[air] = wa * ph / (4 * np.pi) * sun_trans(pa, shat, atm['ext'], c, K); w[air] = wa
            probs = np.stack(sc, axis=1); probs /= np.maximum(probs.sum(axis=1, keepdims=True), 1e-300); which = np.minimum((u[air, 1][:, None] > np.cumsum(probs, axis=1)).sum(axis=1), probs.shape[1] - 1)
            xi = u[air, 2]; m2 = np.empty(len(pa))
            for ci, q in enumerate(comps):
                sel = which == ci
                if sel.any(): m2[sel] = M.psample(q, xi[sel])
            if c is not None:
                sel = which == len(comps)
                if sel.any(): g = c['g']; m2[sel] = (1 + g * g - ((1 - g * g) / (1 - g + 2 * g * xi[sel])) ** 2) / (2 * g)
            d[air] = M.rotate(d[air], np.clip(m2, -1, 1), 2 * np.pi * u[air, 3])
        if onground.any():
            pg = pos[onground]; nrm = pg / np.linalg.norm(pg, axis=1)[:, None]; mu0 = nrm @ shat
            est[onground] = w[onground] * atm['albedo'] * np.maximum(mu0, 0) / np.pi * np.where(mu0 > 0, sun_trans(pg + nrm * 1e-6, shat, atm['ext'], c, K), 0.0)
            w[onground] *= atm['albedo']; d[onground] = M.rotate(nrm, np.sqrt(u[onground, 2]), 2 * np.pi * u[onground, 3]); pos[onground] = pg + nrm * 1e-6
        L[k] += est.sum()
        smax, cum, ground = ray(pos, d, atm['ext'], c, K); ts = -np.log(np.maximum(1 - u[:, 0], 1e-300)); hit = ts < cum[:, -1]
        newpos = place(pos, d, smax, cum, ts); endpos = pos + d * smax[:, None]; alive = hit | ground
        pos = np.where(hit[:, None], newpos, endpos)[alive]; onground = (~hit & ground)[alive]; d = d[alive]; w = w[alive]; ident = ident[alive]
        keep = w > 1e-7
        if not keep.all(): pos, d, w, onground, ident = pos[keep], d[keep], w[keep], onground[keep], ident[keep]
    return L
