# Twilight overhead with a cloud that is a layer in one place, by direct sums (no random numbers): the light scattered
# ONCE and the light scattered TWICE, as in ~/night/model/twimc.py (single, second), with a cloud added.
# The cloud (tw3.cloud): a slab between two heights over a patch set out along the Sun's direction; vertical optical
# depth tau; it scatters by a Henyey-Greenstein phase function and absorbs nothing. What it does here:
#   - it shades the air behind it from the Sun (a table of the cloud's thickness along every sunbeam);
#   - it stands in the way between a first scattering (at B) and the second (at A, on the line straight up from the meter);
#   - its own particles scatter: sunlight at B if the cloud is sunlit, and at A if the cloud is over the meter;
#   - over the meter it dims what comes down the line of sight.
# Left out: light scattered three times and more; refraction.
import sys, importlib.util
import numpy as np
sys.path.insert(0, '/home/agent1/cloudmodel/src'); import tw3
M = tw3.M; RE, RT, ZC, ZTOP = M.RE, M.RT, M.ZC, M.ZTOP
def shadow_table(c, shat, nu=160, nv=61, nt=500):
    """the cloud's length (km) along each sunbeam, sunward of every point: beams are told by u (distance from the Earth's
    centre across the beam, in the plane of the Sun's direction and the meter's vertical) and v (across that plane); t runs toward the Sun"""
    e1 = np.array([shat[2], 0.0, -shat[0]]); e1 = e1 if e1[2] > 0 else -e1                       # across the beams, pointing to the meter's side of the Earth's centre
    a = np.radians(np.array([c['a0'], c['a1']])); corners = np.array([[(RE + z) * np.sin(x), 0.0, (RE + z) * np.cos(x)] for z in (c['zb'], c['zt']) for x in np.linspace(a[0], a[1], 60)])
    tt = corners @ shat; t0, t1 = tt.min() - 30.0, tt.max() + 30.0; hv = min(c['half'], 30.0) * np.pi / 180 * (RE + c['zt']) + 20.0
    ug = np.linspace(RE - 5.0, RE + c['zt'] + 1.0, nu); vg = np.linspace(-hv, hv, nv); tg = np.linspace(t0, t1, nt); dt = tg[1] - tg[0]
    G = np.zeros((nu, nv, nt), np.float32)
    for i, u in enumerate(ug):
        p = u * e1[None, None, :] + vg[:, None, None] * np.array([0.0, 1.0, 0.0])[None, None, :] + tg[None, :, None] * shat[None, None, :]
        ins = tw3.inside(c, p).astype(np.float32) * dt; G[i] = np.cumsum(ins[:, ::-1], axis=1)[:, ::-1] - 0.5 * ins          # what lies sunward of the point
    return dict(e1=e1, shat=shat, ug=ug, vg=vg, tg=tg, G=G)
def shadow(tabc, P):
    """the cloud's length along the sunbeam, sunward of points P (n, 3)"""
    u = P @ tabc['e1']; v = P[:, 1]; t = P @ tabc['shat']; ug, vg, tg, G = tabc['ug'], tabc['vg'], tabc['tg'], tabc['G']
    iu = np.rint((u - ug[0]) / (ug[1] - ug[0])).astype(int); iv = np.rint((v - vg[0]) / (vg[1] - vg[0])).astype(int); it = np.rint((t - tg[0]) / (tg[1] - tg[0])).astype(int)
    ok = (iu >= 0) & (iu < len(ug)) & (iv >= 0) & (iv < len(vg)) & (it < len(tg)); out = np.zeros(len(P))
    out[ok] = G[iu[ok], iv[ok], np.maximum(it[ok], 0)]; return out
def los(atm, c, zA):
    """transmission from the meter up to each height on the line of sight, and whether that height lies in the cloud"""
    zfine = np.arange(0.0, ZTOP, 0.05) + 0.025; e = np.interp(zfine, ZC, atm['ext']); over = c is not None and c['a0'] <= 0.0 < c['a1']
    if over: e = e + c['beta'] * ((zfine >= c['zb']) & (zfine <= c['zt']))
    return np.exp(-np.interp(zA, zfine, np.cumsum(e * 0.05))), (over & (zA >= c['zb']) & (zA <= c['zt'])) if c is not None else np.zeros(len(zA), bool)
def once(atm, depth_deg, c=None, tab=None, tabc=None, n=4000):
    dl = np.radians(depth_deg); shat = np.array([np.cos(dl), 0.0, -np.sin(dl)]); tab = tab or M.sun_table(atm)
    zs = (np.arange(n) + 0.5) / n * ZTOP; dz = ZTOP / n; pos = np.zeros((n, 3)); pos[:, 2] = RE + zs; tl, inc = los(atm, c, zs)
    chi = np.full(n, 90.0 + depth_deg); ts = M.table_lookup(tab, zs, chi)
    if c is not None: ts = ts * np.exp(-c['beta'] * shadow(tabc or shadow_table(c, shat), pos))
    mu = -np.sin(dl); src = M.at_height(pos, atm['sca']) * M.phase_mix(atm, pos, np.full(n, mu)) + (c['beta'] * M.pHG(c['g'], mu) * inc if c is not None else 0.0)
    return float((src / (4 * np.pi) * tl * ts * dz).sum())
def twice(atm, depth_deg, c=None, tab=None, tabc=None, nel=160, naz=48, ns=200):
    dl = np.radians(depth_deg); shat = np.array([np.cos(dl), 0.0, -np.sin(dl)]); tab = tab or M.sun_table(atm)
    if c is not None and tabc is None: tabc = shadow_table(c, shat)
    zA = np.concatenate([np.arange(0.125, 12.0, 0.25), np.arange(12.5, 40.0, 1.0), np.arange(41.0, 100.0, 2.0)]); wA = np.gradient(zA); wA[0] = 0.25; tl, incA = los(atm, c, zA)
    u = (np.arange(nel) + 0.5) / nel * 2 - 1; el = np.pi / 2 * np.sign(u) * np.abs(u) ** 2.0; wel = np.pi / 2 * 2.0 * np.abs(u) * (2.0 / nel) * np.cos(el)
    half_sky = c is None or c['half'] >= 0                      # the cloud is the same on both sides of the Sun's direction: half the sky, doubled
    az = (np.arange(naz) + 0.5) / naz * np.pi; waz = 2 * np.pi / naz
    EL, AZ = np.meshgrid(el, az, indexing='ij'); W = (wel[:, None] * waz * np.ones_like(AZ)).ravel()
    D = np.stack([np.cos(EL.ravel()) * np.cos(AZ.ravel()), np.cos(EL.ravel()) * np.sin(AZ.ravel()), np.sin(EL.ravel())], axis=1); muA = D[:, 2]; cosB = D @ shat; total = 0.0
    for ia, za in enumerate(zA):
        pos = np.zeros((len(D), 3)); pos[:, 2] = RE + za; r0 = RE + za; pd = r0 * D[:, 2]; b2 = r0 * r0 - pd * pd; ground = (pd < 0) & (b2 < RE * RE)
        smax = np.where(ground, -pd - np.sqrt(np.maximum(RE * RE - b2, 0.0)), -pd + np.sqrt(np.maximum(RT * RT - b2, 0.0)))
        t = (np.arange(ns) + 0.5) / ns; s = smax[:, None] * t ** 2; ds = smax[:, None] * 2 * t / ns
        B = pos[:, None, :] + D[:, None, :] * s[:, :, None]; rB = np.linalg.norm(B, axis=2); zB = rB - RE
        e = np.interp(zB, ZC, atm['ext'], left=atm['ext'][0], right=0.0); src = np.zeros_like(zB)
        for q in atm['comps']: src += np.interp(zB, ZC, q['sca'], left=q['sca'][0], right=0.0) * (M.pcomp(q, cosB)[:, None])
        chi = np.degrees(np.arccos(np.clip((B @ shat) / rB, -1, 1))); ts = M.table_lookup(tab, zB.ravel(), chi.ravel()).reshape(zB.shape)
        if c is not None:
            band = (zB >= c['zb']) & (zB <= c['zt'])
            if band.any():
                inc = np.zeros(zB.shape, bool); inc[band] = tw3.inside(c, B[band]); e = e + c['beta'] * inc; src = src + c['beta'] * inc * (M.pHG(c['g'], cosB)[:, None])
            lit = ts > 0
            if lit.any(): sh = np.zeros(zB.shape); sh[lit] = shadow(tabc, B[lit]); ts = ts * np.exp(-c['beta'] * sh)
        tau = np.cumsum(e * ds, axis=1) - 0.5 * e * ds; inner = (src / (4 * np.pi) * np.exp(-tau) * ts * ds).sum(axis=1)
        if ground.any():
            Gp = pos[ground] + D[ground] * smax[ground][:, None]; nrm = Gp / np.linalg.norm(Gp, axis=1)[:, None]; mu0 = nrm @ shat; tg = np.exp(-(tau[ground, -1] + 0.5 * e[ground, -1] * ds[ground, -1]))
            tsg = M.table_lookup(tab, np.zeros(mu0.size), np.degrees(np.arccos(np.clip(mu0, -1, 1))))
            if c is not None: tsg = tsg * np.exp(-c['beta'] * shadow(tabc, Gp + nrm * 1e-3))
            inner[ground] += atm['albedo'] * np.maximum(mu0, 0) / np.pi * tg * tsg
        pa = np.zeros(len(D))
        for q in atm['comps']: pa += float(np.interp(za, ZC, q['sca'])) * M.pcomp(q, muA)
        if incA[ia]: pa += c['beta'] * M.pHG(c['g'], muA)
        total += float((W * pa / (4 * np.pi) * inner).sum()) * tl[ia] * wA[ia]
    return total
