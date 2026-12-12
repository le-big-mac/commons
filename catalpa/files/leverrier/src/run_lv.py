# run_lv.py: Le Verrier's own figures through the Neptune study's exact sums. THE PROGRAM OF THE LOCKED RUN.
#   run_lv.py OUT            his 115 mean equations of condition (data/lv78.tsv)
#   DRY=k run_lv.py OUT      a dry run: a made-up table in his table's form (a faultless watch at his dates with made-up
#                            errors, vector k of a seed kept apart from the tries'; written to out/dry-table-k.tsv and
#                            read back by the same code that reads his); his own table is not read
# Parts: (a) each belief on the main watch; (b) made-up tries at his dates; (c) his printed orbit in exact gravity;
# (d) the lines of the sheet; (e) the watch weighed and cut otherwise, and whether the verdicts stand there.
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import watch
from watch import *
from multiprocessing import Pool
DRY = os.environ.get('DRY'); NTRY = int(os.environ.get('NTRY', 400)); VARIANTS = os.environ.get('VARIANTS', '1') == '1'
FAMS = ['lv36', 'ad37', 'lv', 'w36c', 'bode', 'truec', 'truee', 'truer', 'free']; VF = ['lv36', 'ad37', 'truee', 'truec', 'free']
S = None; MORB = None; DRYTAB = None
def dry_noise(k): return np.random.default_rng([20261214, int(k)]).standard_normal(115)          # apart from the tries' seed
def get(kind='main', **kw):
    """The setting and the figures (observed less computed, seconds): his own, or in a dry run the made-up table's."""
    if DRY is None: return his_watch(kind, figures=True, **kw)
    kw.pop('change', None); return his_watch(kind, figures=True, table=DRYTAB, **kw)
def work(args):
    k, fam = args; v = S.yt + S.proj(noise(k)[S.slots])
    if fam == 'orbit': return float((v - MORB) @ (v - MORB)), 0.0, 0.0
    r = search(S, v, fam, None)
    return angdiff(r['pred'], S.true_pred), r['chi2'], r['x'][0]
def one(args):
    fam, v, K = args
    try: return fam, search(S, v, fam, K)
    except Exception as ex: return fam, dict(failed=repr(ex))
def fits(pool, v, fams): return dict(pool.map(one, [(f, v, 12) for f in fams]))
def both(v, fams):
    with Pool(16) as p2: return fits(p2, v, fams), fits(p2, S.yt, fams)          # a new pool: its workers are forked with the setting as it now stands
def sector(args):
    v, x0, fam = args; c, x, pred, nfev, status = polish(S, v, x0, fam); return c, angdiff(pred, S.true_pred), x[0], x[1], x[4], status
def sectors(pool, v, fam):
    """The refined best of every twelfth of the sky (as mach.search does, but all are told)."""
    py = S.p @ v; m = py / S.pp; gain = py * py / S.pp; ok = (m > 0) & (m < MMAX) & family_mask(S.G, fam); gain = np.where(ok, gain, -1.0)
    sec = (np.degrees(S.pred) // 30).astype(int) % 12; starts = []
    for k in range(12):
        j = np.where(sec == k)[0]
        if len(j) and gain[j].max() > 0: i = j[np.argmax(gain[j])]; starts.append((v, np.concatenate([S.G[i], [m[i]]]), fam))
    return sorted(pool.map(sector, starts))
def lv_orbit():
    """Le Verrier's printed orbit, from the memoir itself: eccentricity 0.10761, perihelion 284 deg 45 min 8 sec and mean
    anomaly 34 deg 1 min 56 sec on 1 January 1847 (page 236; so the mean longitude is 318 deg 47 min 4 sec), distance 36.154
    (page 240), mass 1.072714 ten-thousandths of the Sun's, 1/9322 (no. 137, page 234). Longitudes are of the equinox of
    that day. Taken as the planet's ellipse about the Sun at that instant in the plane of the ecliptic, turned to the equinox
    of J2000 by the precession in longitude."""
    def prec(year):
        T = (year - 2000.0) / 100.0; return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
    ep = 2000.0 + (2395662.5 - J2000) / 365.25; p = prec(ep); peri = 284 + 45 / 60 + 8 / 3600; anom = 34 + 1 / 60 + 56 / 3600
    return ep, peri + anom + p, 36.154, 0.10761, peri + p, 1.072714e-4 * GMALL[0] / GMN
def offs(R, fam): return angdiff(R[fam]['pred'], S.true_pred) if 'failed' not in R[fam] else float('nan')
def note(R, fam): return ' [FAILED: ' + R[fam]['failed'] + ']' if 'failed' in R[fam] else (' [stopped at the limit of evaluations]' if R[fam]['status'] == 0 else '')
if __name__ == '__main__':
    outp = sys.argv[1]; t0 = time.time(); set_truth_real()
    f = open(outp, 'w')
    def out(s=''): f.write(s + '\n'); f.flush()
    G = std_grid()
    if DRY is not None:
        S0 = his_watch('main'); DRYTAB = os.path.join(os.path.dirname(os.path.abspath(outp)), f'dry-table-{DRY}.tsv'); write_table(DRYTAB, S0.y + S0.sig * dry_noise(DRY))
    S, y = get('main'); S.load(G); prepare(S); v = S.proj(S.w * y); ne = S.nearly; n = np.array([q['nobs'] for q in S.rows])
    out((f'A DRY RUN: a made-up table in his table\'s form ({os.path.basename(DRYTAB)}: a faultless watch at his dates with made-up errors, vector {DRY}), read by the code that reads his; his own table was not read.') if DRY else 'Le Verrier\'s own figures (his 115 mean equations of condition, no. 78): observed less computed, in geocentric longitude.')
    out(f'The main watch: {len(S.yrs)} rows ({ne} of early sightings at {watch.EARLY_S:g} seconds each; {len(S.yrs) - ne} modern at {watch.SINGLE_S:g}/sqrt(n) seconds). The planet on 1 January 1847: {np.degrees(S.true_pred):.2f} degrees.')
    out(f'Chi-square with no planet: the figures {float(v @ v):.0f}; a faultless watch {float(S.yt @ S.yt):.0f}')
    # his printed orbit's pull at the watch's dates
    ep, lam, a_, e_, vp_, mN = lv_orbit()
    gm_e, Se = mach.truth_states(np.array([ep, T_PRED])); gm4, st4 = gm_e[:4], Se[0][:4]
    ps = kepler_state(gm4[0] + mN * GMN, np.array([a_]), np.array([e_]), np.array([np.radians(vp_)]), np.array([np.radians(lam)]), jd(ep), jd(ep))[0]
    tt = np.concatenate([S.times, [S.tpred]])
    w_ = run(gm4, st4, jd(ep), tt, np.concatenate([[mN * GMN], ps]), 'lon', 8.0)[0]; wo = run(gm4, st4, jd(ep), tt, DUMMY, 'lon', 8.0)[0]
    pull = ((w_[:-1, 0] - wo[:-1, 0] + np.pi) % (2 * np.pi) - np.pi) * AS; MORB = S.proj(S.w * pull); place = angdiff(w_[-1, 1], S.true_pred)
    with Pool(16) as pool:
        # (a)
        A = fits(pool, v, FAMS); A0 = fits(pool, S.yt, FAMS); At = fits(pool, -v, ['lv36'])
        out('\n(a) each belief: where exact sums put the planet (off: degrees from the planet, minus is behind)')
        out('  family   the figures: off      a      e   mass  chi-square  leftovers rms early, modern (arcsec; modern as one observation)  evaluations | a faultless watch: off  chi-square')
        for fam in FAMS:
            r = A[fam]
            if 'failed' in r: out(f'  {fam:6s}  {note(A, fam)}'); continue
            x = r['x']; lo = (v - model(S, *x)[0]) / S.w
            out(f'  {fam:6s}        {offs(A, fam):+7.2f}  {x[0]:6.2f}  {x[1]:.3f}  {x[4]:5.2f}  {r["chi2"]:8.1f}     {np.sqrt((lo[:ne]**2).mean()):5.2f}  {np.sqrt((lo[ne:]**2 * n[ne:]).mean()):5.2f}                                         {r["nfev"]:4d}{note(A, fam)} | {offs(A0, fam):+7.2f}  {A0[fam]["chi2"]:8.2f}{note(A0, fam)}')
        off = {fam: offs(A, fam) for fam in FAMS}; off0 = {fam: offs(A0, fam) for fam in FAMS}
        if 'failed' not in At['lv36']: out(f'  a check of the sign: the figures with their sign turned, lv36: chi-square {At["lv36"]["chi2"]:.0f} of {float(v @ v):.0f}, mass {At["lv36"]["x"][4]:.1f} Neptunes (no sensible planet should come)')
        out('  free on the figures, the refined best of each twelfth of the sky (chi-square, off, distance, e, mass): ' + '; '.join(f'{c:.1f} {o:+.1f} {a:.2f} {e:.3f} {m:.2f}{"*" if st == 0 else ""}' for c, o, a, e, m, st in sectors(pool, v, 'free')))
        # (b)
        out(f'\n(b) {NTRY} made-up tries on a faultless watch at his dates (independent errors of the sizes above; vectors of seed {watch.NDRAW_SEED})')
        T = {}
        for fam in ('lv36', 'ad37', 'lv', 'truee', 'truec', 'free'):
            res = pool.map(work, [(k, fam) for k in range(NTRY)]); o = np.array([r[0] for r in res]); T[fam] = o
            out(f'  {fam:6s} middle {np.median(o):+6.2f}, spread {(np.percentile(o, 84) - np.percentile(o, 16)) / 2:.2f}, from {o.min():+.2f} to {o.max():+.2f}; within 5 degrees {int(np.sum(np.abs(o) <= 5))}; at {off[fam]:+.2f} (the figures\' answer) or further ahead: {int(np.sum(o >= off[fam]))}; or further behind: {int(np.sum(o <= off[fam]))}; middle chi-square {np.median([r[1] for r in res]):.1f}' + (f'; distance under 33 au in {int(np.sum(np.array([r[2] for r in res]) < 33))}' if fam == 'free' else ''))
        corb = np.array([r[0] for r in pool.map(work, [(k, 'orbit') for k in range(NTRY)])])
        # (c)
        cown = float((v - MORB) @ (v - MORB)); k = float(MORB @ v) / float(MORB @ MORB); cfree = float(v @ v) - float(MORB @ v) ** 2 / float(MORB @ MORB); lo = (v - MORB) / S.w
        c0own = float((S.yt - MORB) @ (S.yt - MORB)); k0 = float(MORB @ S.yt) / float(MORB @ MORB); c0free = float(S.yt @ S.yt) - float(MORB @ S.yt) ** 2 / float(MORB @ MORB)
        p5 = float(np.percentile(corb, 5)); nlow = int(np.sum(corb <= cown))
        out(f'\n(c) his printed orbit (a 36.154, e 0.10761, mass {mN:.2f} Neptunes) in exact gravity, Uranus\'s own four corrections fitted afresh: its planet on 1 January 1847 is {place:+.2f} degrees from the real one')
        out(f'  against the figures: chi-square {cown:.0f} with its own mass; {cfree:.0f} with the best mass for its shape ({k * mN:.2f} Neptunes); leftovers with its own mass, rms: early {np.sqrt((lo[:ne]**2).mean()):.1f}, modern (as one observation) {np.sqrt((lo[ne:]**2 * n[ne:]).mean()):.1f} arcsec')
        out(f'  against a faultless watch: chi-square {c0own:.0f} with its own mass; {c0free:.0f} with the best mass ({k0 * mN:.2f} Neptunes)')
        out(f'  against the {NTRY} made-up tries, with its own mass: chi-square from {corb.min():.0f} to {corb.max():.0f}, middle {np.median(corb):.0f}, the 5th in a hundred {p5:.0f}; tries that leave as little as the figures or less: {nlow}')
        # (d) the lines
        out('\n(d) the lines of the sheet (a figure within 0.05 degree, 0.05 au or 2 in 100 of its mark is at the edge: undecided)')
        def line(i, value, held, edge, text, fams=(), void=None):
            nt = ''.join(note(A, q) for q in fams) + ''.join(note(A0, q) for q in fams if i in ('L3', 'L4', 'L5'))
            verdict = ('VOID (' + void + ')') if void else ('VOID' if (value != value or 'FAILED' in nt) else ('AT THE EDGE (undecided)' if edge else ('HELD' if held else 'FAILED')))
            out(f'  {i}: {verdict}. {text}{nt}')
        dl, dc = off['lv36'] - off0['lv36'], off['truec'] - off0['truec']; afree = A['free']['x'][0] if 'failed' not in A['free'] else float('nan'); cf = A['free']['chi2'] if 'failed' not in A['free'] else float('nan')
        line('L1', off['lv36'], off['lv36'] <= -5.0, abs(off['lv36'] + 5.0) <= 0.05, f'lv36 on the figures: {off["lv36"]:+.2f} (the line: five degrees or more behind)', ['lv36'])
        line('L3', dc, dc >= 2.0, abs(dc - 2.0) <= 0.05, f'truec on the figures less truec on a faultless watch: {dc:+.2f} (the line: +2.0 or more)', ['truec'])
        line('L4', dc, abs(dc) < 2.0, abs(abs(dc) - 2.0) <= 0.05, f'the same: {dc:+.2f} (the line: within 2.0 either way)', ['truec'])
        line('L5', dl, abs(dl) <= 3.0, abs(abs(dl) - 3.0) <= 0.05, f'lv36 on the figures less lv36 on a faultless watch: {dl:+.2f} (the line: within 3.0 either way)', ['lv36'])
        line('L6', off['truee'], abs(off['truee']) <= 5.0, abs(abs(off['truee']) - 5.0) <= 0.05, f'truee on the figures: {off["truee"]:+.2f} (the line: within five degrees of the planet)', ['truee'])
        line('L7', afree, afree < 33.0, abs(afree - 33.0) <= 0.05, f'free on the figures: distance {afree:.2f} (the line: under 33)', ['free'], void='the fit rests on a limit of its range' if (afree <= 28.55 or afree >= 59.95) else None)
        line('L8', off['free'], abs(off['free']) <= 5.0, abs(abs(off['free']) - 5.0) <= 0.05, f'free on the figures: {off["free"]:+.2f} (the line: within five degrees of the planet)', ['free'])
        line('L9', cown, cown < p5, abs(cown / p5 - 1) <= 0.02, f'his printed orbit against the figures: chi-square {cown:.0f}; against the made-up tries the 5th in a hundred is {p5:.0f} (the line: the figures leave less than that)')
        line('L10', cf, 60.0 <= cf <= 180.0, min(abs(cf / 60.0 - 1), abs(cf / 180.0 - 1)) <= 0.02, f'the best orbit with the distance free leaves chi-square {cf:.1f} on {len(S.yrs)} rows (the line: from 60 to 180)', ['free'])
        out(f'  for the reading: made-up tries of truec at the figures\' {off["truec"]:+.2f} or further ahead: {int(np.sum(T["truec"] >= off["truec"]))} of {NTRY}; or further behind: {int(np.sum(T["truec"] <= off["truec"]))}')
        out(f'  ({time.time() - t0:.0f} s to here)')
    # (e) variants
    if VARIANTS:
        mach.FAMILIES['lv36e'] = (36.15, 36.15, 0.40)
        out('\n(e) the watch weighed and cut otherwise. Off on the figures | on a faultless watch, for lv36, ad37, truee, truec, free (and free\'s distance); then truec less its faultless, lv36 less its faultless')
        V = [('main (early 7, modern 6.5/sqrt n)', 'main', {}), ('modern 3/sqrt n', 'main', dict(single=3.0)), ('modern 8/sqrt n', 'main', dict(single=8.0)), ('every modern row 3 seconds', 'rows3', {}),
             ('early 3.5', 'main', dict(early=3.5)), ('early 14', 'main', dict(early=14.0)), ('early 7/sqrt n', 'rootn', {}), ('Flamsteed\'s 1690 at 25 seconds', 'main', dict(e1690=25.0)),
             ('without Flamsteed\'s 1690', 'no1690', {}), ('his own weights in his final solution', 'hiswts', {}), ('his own tolerances as the errors', 'histol', {}), ('the modern rows alone', 'modern', {}), ('without the rows after 1840', 'to1840', {}),
             ('the constant of May 1814 as -39.1', 'main', dict(change={(1814, 5): -39.1})), ('the constant of Sept 1845 as +112.1', 'main', dict(change={(1845, 9): 112.1}))]
        D = {}
        for name, kind, kw in V:
            if DRY is not None and 'change' in kw: out(f'  {name:36s} (not in a dry run)'); continue
            if kind == 'rows3':
                S, y = get('main'); sig = np.where(np.arange(len(S.yrs)) < S.nearly, watch.EARLY_S, 3.0); S2 = setting_g(S.yrs, sig); S2.rows, S2.nearly, S2.slots = S.rows, S.nearly, S.slots; S = S2
            else: S, y = get(kind, **kw)
            S.load(G); prepare(S); v = S.proj(S.w * y); B, B0 = both(v, VF)
            D[name] = (offs(B, 'truec') - offs(B0, 'truec'), offs(B, 'lv36') - offs(B0, 'lv36'), offs(B, 'lv36'))
            out(f'  {name:36s} ' + ' '.join(f'{offs(B, q):+7.2f}' for q in VF) + f' ({B["free"]["x"][0] if "failed" not in B["free"] else float("nan"):5.2f}) | ' + ' '.join(f'{offs(B0, q):+7.2f}' for q in VF) + f' ({B0["free"]["x"][0] if "failed" not in B0["free"] else float("nan"):5.2f}) | {D[name][0]:+6.2f} {D[name][1]:+6.2f}' + ''.join(note(B, q) for q in VF))
        S, y = get('main'); S.load(np.vstack([G, grid([36.15], [0.25, 0.30, 0.35, 0.40], 12, 120)])); prepare(S); v = S.proj(S.w * y); B, B0 = both(v, ['lv36e'])
        e40 = offs(B, 'lv36e')
        out(f'  his distance with the eccentricity allowed to 0.40 (main watch): the figures {e40:+.2f} (e {B["lv36e"]["x"][1]:.3f}); a faultless watch {offs(B0, "lv36e"):+.2f} (e {B0["lv36e"]["x"][1]:.3f})')
        side = lambda d: 'forward' if d >= 2.0 else ('none' if abs(d) < 2.0 else 'backward')
        NAMED = ['modern 3/sqrt n', 'early 14', 'without Flamsteed\'s 1690', 'his own weights in his final solution', 'without the rows after 1840']
        m = D['main (early 7, modern 6.5/sqrt n)']
        out(f'  the pull at the circle (truec less faultless: +2.0 or more is forward, within 2.0 none, -2.0 or less backward): main watch {side(m[0])}; ' + '; '.join(f'{q}: {side(D[q][0])} ({D[q][0]:+.2f})' for q in NAMED) + ('. THE SAME IN ALL FIVE.' if all(side(D[q][0]) == side(m[0]) for q in NAMED) else '. NOT THE SAME IN ALL FIVE.'))
        out(f'  five degrees or more behind at his distance: main watch {"yes" if m[2] <= -5 else "no"} ({m[2]:+.2f}); ' + '; '.join(f'{q}: {"yes" if D[q][2] <= -5 else "no"} ({D[q][2]:+.2f})' for q in NAMED) + f'; the eccentricity allowed to 0.40: {"yes" if e40 <= -5 else "no"} ({e40:+.2f})' + ('. THE SAME IN ALL SIX.' if all((D[q][2] <= -5) == (m[2] <= -5) for q in NAMED) and ((e40 <= -5) == (m[2] <= -5)) else '. NOT THE SAME IN ALL SIX.'))
    out(f'\n{time.time() - t0:.0f} s'); f.close()
