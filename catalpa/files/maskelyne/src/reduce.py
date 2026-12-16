#!/usr/bin/env python3
"""Maskelyne's sector observations on Schiehallion (Phil. Trans. 1775, pp. 536-541), all computed.

usage: reduce.py count      what is typed: observations by side and face, stars, marks; NOTHING reduced
       reduce.py stars      each star row matched to the catalogue (its reckoned zenith distance beside the printed point)
       reduce.py real       the reduction (refuses unless sheet/SEALED-AT exists)
       reduce.py rehearse   the same on a made-up table: MSK_DATA=folder MSK_OUT=folder

An observation's zenith distance, north positive, in seconds: divisions x 201.561854 + parts x 1.0137545.
y = that zenith distance less (the star's apparent declination at its passage - 56 40 00).
R1: y = [star] - [north side] x DPHI + [east +1, west -1] x zero[side], least squares over the observations he did
not mark with a colon. DPHI is the difference of latitude, north station less south.

The rule for readings a whole revolution (41.56") or a whole division (201.56") out, fixed before the seal: the
difference of latitude and the two zeros are first taken from a fit in which a far-out reading pulls no harder than
a near one (Huber's weights); with them every reading of a star is brought to one station and one face. Where a
star's readings then fall into clumps more than 20" apart, a clump whose middle lies within 4" (or three and a half
times the scatter of one reading, if that is more; never more than 8") of one revolution or one division from the
middle of the star's chief clump (the one with the most unmarked readings) is taken as a slip
of the revolution or of the point: mended by that whole amount and listed. A clump that answers to neither is
listed and left as it stands. Everything after is reckoned from the readings so mended; R1 unmended stands beside.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stars as ST

HOME = os.path.expanduser('~/maskelyne/')
DATA = os.environ.get('MSK_DATA', HOME + 'data/')
OUT = os.environ.get('MSK_OUT', HOME + 'out/')
DIV = 201.561854; PART = 1.0137545; PHI0 = ST.LAT0 * 3600.0
REV = 41 * PART                                   # one revolution of the micrometer, 41.56"
JDM = ST.jd_of(1774, 9, 1)                        # the drift term is reckoned from 1 September, in tens of days
DRAWS = int(os.environ.get('MSK_DRAWS', '20000')) # stars drawn again; nights drawn again
DIM = {7: 31, 8: 31, 9: 30, 10: 31}
L = []


def pr(s=''):
    print(s); L.append(s)


def load():
    O = []
    for i, line in enumerate(open(DATA + 'obs.tsv', encoding='utf-8')):
        if i == 0:
            continue
        w = line.rstrip('\n').split('\t')
        O.append(dict(side=w[0], page=w[1], row=int(w[2]), star=w[3], limb=int(w[4]), face=w[5], month=int(w[6]), day=int(w[7]), mic=float(w[8]), colons=int(w[9]), raw=w[10]))
    SL = {}
    for i, line in enumerate(open(DATA + 'starlist.tsv', encoding='utf-8')):
        if i:
            w = line.rstrip('\n').split('\t'); SL[w[0]] = dict(limb=int(w[1]), num=w[2], let=w[3], con=w[4])
    return O, SL


def count(O, SL):
    pr('observations: %d; south side %d (east %d, west %d), north side %d (west %d, east %d)' % (len(O), sum(o['side'] == 'S' for o in O),
       sum(o['side'] == 'S' and o['face'] == 'E' for o in O), sum(o['side'] == 'S' and o['face'] == 'W' for o in O), sum(o['side'] == 'N' for o in O),
       sum(o['side'] == 'N' and o['face'] == 'W' for o in O), sum(o['side'] == 'N' and o['face'] == 'E' for o in O)))
    pr('marked with one colon %d, with two %d' % (sum(o['colons'] == 1 for o in O), sum(o['colons'] == 2 for o in O)))
    st = sorted(SL); both = [s for s in st if any(o['star'] == s and o['side'] == 'S' for o in O) and any(o['star'] == s and o['side'] == 'N' for o in O)]
    pr('stars: %d; seen on both sides %d; on the south side only: %s; on the north side only: %s' % (len(st), len(both),
       ', '.join(s for s in st if s not in both and any(o['star'] == s and o['side'] == 'S' for o in O)) or 'none',
       ', '.join(s for s in st if s not in both and any(o['star'] == s and o['side'] == 'N' for o in O)) or 'none'))
    for face in 'WE':
        n = [s for s in both if any(o['star'] == s and o['side'] == 'S' and o['face'] == face for o in O) and any(o['star'] == s and o['side'] == 'N' and o['face'] == face for o in O)]
        pr('   stars seen on both sides with the limb %s: %d' % ('west' if face == 'W' else 'east', len(n)))
    nights = sorted(set((o['side'], o['month'], o['day']) for o in O))
    pr('dates: %d; south side %d-%02d to %d-%02d, north side %d-%02d to %d-%02d' % (len(nights), min(n[1:] for n in nights if n[0] == 'S')[0], min(n[1:] for n in nights if n[0] == 'S')[1],
       max(n[1:] for n in nights if n[0] == 'S')[0], max(n[1:] for n in nights if n[0] == 'S')[1], min(n[1:] for n in nights if n[0] == 'N')[0], min(n[1:] for n in nights if n[0] == 'N')[1],
       max(n[1:] for n in nights if n[0] == 'N')[0], max(n[1:] for n in nights if n[0] == 'N')[1]))
    return dict(n=len(O), stars=len(st), both=len(both), marked=sum(o['colons'] > 0 for o in O), nights=len(nights))


def identify(O, SL, quiet=False):
    """each star of the list matched to the catalogue; returns label -> catalogue star, and how many answer to the sheet's M2"""
    S = ST.load_bsc(); ID = {}; rows = []
    for lab in sorted(SL):
        sl = SL[lab]; cands = []
        if sl['num']:
            cands = ST.find(S, sl['num'], sl['con'])
        if not cands and sl['let']:
            cands = ST.find(S, sl['let'], sl['con'])
        how = 'by its printed name'
        obs = [o for o in O if o['star'] == lab]
        if not obs:                                   # a star of the list with no observation (a made-up table can have one)
            continue
        south = [o for o in obs if o['side'] == 'S'] or obs      # the south side is where the catalogue's place answers to latitude 56 40 nearly; the north side lies a minute off
        zo = sum(o['limb'] * DIV + o['mic'] * PART for o in south) / len(south)
        def pred(s):
            return ST.app_dec(s, 1774, 8, 28)[0] - PHI0
        if not cands:
            cands = [s for s in S if s['con'] == sl['con'] and abs(pred(s) - zo) < 300]; how = 'NO SUCH NAME in the catalogue: taken by its place in the constellation'
        if not cands:
            rows.append((lab, None, None, None, 'NOT FOUND')); continue
        zs = [o['limb'] * DIV + o['mic'] * PART for o in south]
        def off(s):                                   # the catalogue star's place less the nearest of his south-side readings
            return min((pred(s) - z for z in zs), key=abs)
        best = min(cands, key=lambda s: abs(off(s)))
        close = [s for s in cands if abs(pred(s) - pred(best)) <= 60.0]
        if len(cands) > 1:
            best = min(close, key=lambda s: s['v']); how += ' (%d of that name; the nearest taken, the brighter of a close pair)' % len(cands)
        if abs(off(best)) > 60.0:                     # not the star he observed, whatever its name: it gets no place and enters nothing
            rows.append((lab, best, pred(best) - sl['limb'] * DIV, off(best), 'NOT MATCHED: the star of that name passes more than 60" from every one of his south-side readings; left out')); continue
        ID[lab] = best
        rows.append((lab, best, pred(best) - sl['limb'] * DIV, off(best), how))
    m2 = sum(1 for r in rows if r[1] is not None and abs(r[2]) <= DIV and 'NO SUCH' not in r[4] and 'NOT MATCHED' not in r[4])
    if not quiet:
        pr('star as printed      catalogue (HR, name, V)             reckoned z.d. less the printed point   less the nearest of his south-side readings   how matched')
        for lab, b, dl, dz, how in rows:
            if b is None:
                pr('  %-18s %s' % (lab, how)); continue
            pr('  %-18s HR %4d %3s %-4s %s  V %4.2f   %+8.1f"                  %+8.1f"            %s' % (lab, b['hr'], b['flam'], b['bayer'], b['con'], b['v'], dl, dz, how))
        pr('matched under the printed name with the reckoned zenith distance within one division (201.6") of the printed point: %d of %d' % (m2, len(rows)))
    return ID, m2, len(rows)


def shift_date(m, d, k):
    d += k
    while d < 1:
        m -= 1; d += DIM[m]
    while d > DIM[m]:
        d -= DIM[m]; m += 1
    return m, d


def prepare(O, ID, reckoning='astronomical', shift=None):
    """shift: id(observation) -> days by which its date is moved (the noon cases)"""
    for o in O:
        s = ID.get(o['star'])
        o['z0'] = o['limb'] * DIV + o['mic'] * PART; o.setdefault('mend', 0.0); o['z'] = o['z0'] - o['mend']
        if s is None:
            o['y'] = None; continue
        m, d = o['month'], o['day']
        if shift and id(o) in shift:
            m, d = shift_date(m, d, shift[id(o)])
        dec, jd = ST.app_dec(s, 1774, m, d, reckoning)
        o['dec'] = dec; o['jd'] = jd; o['y'] = o['z'] - (dec - PHI0)


def unmarked(o):
    return 0.0 if o['colons'] else 1.0


def fit(O, weight=unmarked, scale_term=False, mult=None, drift=False, lev=False):
    """least squares; returns dict(dphi, cS, cN, k, dr, stars, resid for every observation of a star that is in the fit,
    rms of the unmarked, n used; with lev, dele: the leftover of each observation in the fit reckoned without it)"""
    use = [o for o in O if o['y'] is not None]
    labs = sorted(set(o['star'] for o in use if weight(o) > 0 and (mult is None or mult.get(o['star'], 0) > 0)))
    ix = {s: i for i, s in enumerate(labs)}; ns = len(labs); ik = ns + 3 if scale_term else None; idr = (ns + 3 + (1 if scale_term else 0)) if drift else None
    npar = ns + 3 + (1 if scale_term else 0) + (1 if drift else 0)

    def rowvec(o):
        r = np.zeros(npar); r[ix[o['star']]] = 1.0
        if o['side'] == 'N':
            r[ns] = -1.0
        f = 1.0 if o['face'] == 'E' else -1.0
        r[ns + 1 if o['side'] == 'S' else ns + 2] = f
        if scale_term and o['side'] == 'N':
            r[ik] = o['z'] / 1000.0
        if drift:
            r[idr] = f * (o['jd'] - JDM) / 10.0
        return r
    A = []; b = []; rows = []
    for o in use:
        w = weight(o) * (mult.get(o['star'], 0) if mult is not None else 1.0)
        if w <= 0 or o['star'] not in ix:
            continue
        sw = math.sqrt(w); A.append(rowvec(o) * sw); b.append(o['y'] * sw); rows.append(o)
    A = np.array(A); b = np.array(b)
    x, res, rank, sv = np.linalg.lstsq(A, b, rcond=None)
    out = dict(dphi=float(x[ns]), cS=float(x[ns + 1]), cN=float(x[ns + 2]), k=float(x[ik]) if scale_term else None, dr=float(x[idr]) if drift else None,
               rank=int(rank), npar=npar, n=len(rows), stars={s: float(x[ix[s]]) for s in labs})
    resid = {}
    for o in use:
        if o['star'] in ix:
            resid[id(o)] = float(o['y'] - rowvec(o) @ x)
    out['resid'] = resid
    un = [resid[id(o)] for o in rows if not o['colons']]
    out['rms'] = float(math.sqrt(sum(v * v for v in un) / max(1, len(un) - npar))) if len(un) > npar else float('nan')
    # the formal errors from the normal equations
    try:
        cov = np.linalg.inv(A.T @ A) * out['rms'] ** 2; out['se'] = float(math.sqrt(cov[ns, ns]))
        out['se_dr'] = float(math.sqrt(cov[idr, idr])) if drift else None
    except Exception:
        out['se'] = float('nan'); out['se_dr'] = None
    if lev:
        h = np.einsum('ij,ji->i', A, np.linalg.pinv(A)); out['dele'] = {}
        for o, hi in zip(rows, h):
            out['dele'][id(o)] = (resid[id(o)] / (1.0 - hi)) if 1.0 - hi > 1e-8 else None
    return out


GAP = 20.0


def window_of(sig):
    """how near to a whole revolution or division a clump must lie: 4", or three and a half times the scatter of one
    reading if that is more, and never more than 8" (thirty and fifty parts lie 11" and 9" from a revolution)"""
    return min(8.0, max(4.0, 3.5 * sig))


def kind_of(d, window):
    for name, size in (('revolution', REV), ('division', DIV)):
        for sg in (1.0, -1.0):
            if abs(d - sg * size) <= window:
                return name, sg * size
    return None


def robust_globals(O):
    """the difference of latitude and the zeros from a fit with Huber's weights (the marked left out as ever)"""
    use = [o for o in O if o['y'] is not None and not o['colons']]
    w = {id(o): 1.0 for o in use}; f = None
    for it in range(60):
        f = fit(O, weight=lambda o: 0.0 if o['colons'] else w.get(id(o), 0.0))
        r = [f['resid'][id(o)] for o in use]
        sig = max(0.3, 1.4826 * sorted(abs(v) for v in r)[len(r) // 2]); c = 1.345 * sig
        w2 = {id(o): (min(1.0, c / abs(v)) if abs(v) > 0 else 1.0) for o, v in zip(use, r)}
        delta = max(abs(w2[k] - w[k]) for k in w); w = w2
        if delta < 1e-7:
            break
    f['sig'] = sig                                 # the scatter of one reading by the middle leftover (1.4826 x the median of their sizes)
    return f


def middle(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else 0.5 * (v[n // 2 - 1] + v[n // 2])


def find_slips(O):
    """the rule of the header. Returns (the mends made, the clumps that answer to neither); the observations are changed in place."""
    slips = []; odd = []
    desc = lambda o: dict(page=o['page'], row=o['row'], star=o['star'], side=o['side'], face=o['face'], month=o['month'], day=o['day'], raw=o['raw'], marked=o['colons'])
    for it in range(12):
        g = robust_globals(O); new = 0; odd = []; by = {}; win = window_of(g['sig'])
        for o in O:
            if o['y'] is None:
                continue
            f = 1.0 if o['face'] == 'E' else -1.0
            u = o['y'] + (g['dphi'] if o['side'] == 'N' else 0.0) - f * (g['cS'] if o['side'] == 'S' else g['cN'])
            by.setdefault(o['star'], []).append((u, o))
        for st in sorted(by):
            v = sorted(by[st], key=lambda t: t[0]); clumps = [[v[0]]]
            for t in v[1:]:
                if t[0] - clumps[-1][-1][0] > GAP:
                    clumps.append([t])
                else:
                    clumps[-1].append(t)
            if len(clumps) == 1:
                continue
            mid = [middle([t[0] for t in c]) for c in clumps]
            ch = max(range(len(clumps)), key=lambda i: (sum(1 for t in clumps[i] if not t[1]['colons']), len(clumps[i]), -abs(mid[i])))
            for i, c in enumerate(clumps):
                if i == ch:
                    continue
                d = mid[i] - mid[ch]; k = kind_of(d, win)
                if k:
                    for u, o in c:
                        o['mend'] += k[1]; o['z'] -= k[1]; o['y'] -= k[1]
                    slips.append(dict(kind=k[0], amount=k[1], offset=d, star=st, n=len(c), of=len(v), members=[desc(o) for u, o in c])); new += 1
                else:
                    odd.append(dict(star=st, offset=d, n=len(c), of=len(v), members=[desc(o) for u, o in c]))
        if not new:
            break
    else:
        raise SystemExit('the rule for slips did not come to rest in 12 rounds')
    return slips, odd, dict(window=win, sig=g['sig'], dphi=g['dphi'], cS=g['cS'], cN=g['cN'])


def by_face(O):
    """R2: each face by itself, star unknowns and the difference of latitude; then the mean of the two"""
    r = {}
    for face in 'WE':
        use = [o for o in O if o['y'] is not None and o['face'] == face and not o['colons']]
        labs = sorted(set(o['star'] for o in use)); ix = {s: i for i, s in enumerate(labs)}
        A = np.zeros((len(use), len(labs) + 1)); b = np.zeros(len(use))
        for i, o in enumerate(use):
            A[i, ix[o['star']]] = 1.0; A[i, len(labs)] = -1.0 if o['side'] == 'N' else 0.0; b[i] = o['y']
        x = np.linalg.lstsq(A, b, rcond=None)[0]; r[face] = float(x[len(labs)])
    r['mean'] = 0.5 * (r['W'] + r['E'])
    return r


def by_star(O, marked=False):
    """R3: star by star in one face, the mean of its readings on each side, differenced"""
    out = {'W': {}, 'E': {}}
    for face in 'WE':
        for s in sorted(set(o['star'] for o in O)):
            a = [o['y'] for o in O if o['star'] == s and o['face'] == face and o['side'] == 'S' and o['y'] is not None and (marked or not o['colons'])]
            b = [o['y'] for o in O if o['star'] == s and o['face'] == face and o['side'] == 'N' and o['y'] is not None and (marked or not o['colons'])]
            if a and b:
                out[face][s] = dict(d=sum(a) / len(a) - sum(b) / len(b), nS=len(a), nN=len(b))
    mW = sum(v['d'] for v in out['W'].values()) / max(1, len(out['W'])); mE = sum(v['d'] for v in out['E'].values()) / max(1, len(out['E']))
    return out, mW, mE


def his_twenty(O):
    H = []; p = DATA + 'his20.tsv'
    if not os.path.exists(p):
        return H
    his = []
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('face') or not line.strip():
            continue
        face, star, v = line.rstrip('\n').split('\t'); his.append((face, star, float(v)))
        if not any(o['star'] == star for o in O):
            raise SystemExit('his20.tsv names a star that is in no observation: ' + star)
    for n, (face, star, v) in enumerate(his):
        a = [o for o in O if o['star'] == star and o['face'] == face and o['side'] == 'S' and o['y'] is not None]
        b = [o for o in O if o['star'] == star and o['face'] == face and o['side'] == 'N' and o['y'] is not None]
        d = sorted(x['y'] - y['y'] for x in a for y in b)
        if not d:
            H.append(dict(face=face, star=star, his=v, pairs=0, found=False, nearest=None, chance=0.0, chance_even=0.0, mean=None)); continue
        near = min(d, key=lambda u: abs(u - v))
        # how often a figure that is not this star's would be "found": (1) the other printed figures tried on this star's
        # pairings (figures like his); (2) the share of the even stretch 51 to 58 within 0.3 of some pairing
        others = [u for m, (_, _, u) in enumerate(his) if m != n]
        like = sum(1 for u in others if min(abs(u - w) for w in d) <= 0.3) / max(1, len(others))
        iv = sorted((max(51.0, u - 0.3), min(58.0, u + 0.3)) for u in d if u + 0.3 > 51.0 and u - 0.3 < 58.0); cov = 0.0; end = 51.0
        for lo, hi in iv:
            lo = max(lo, end)
            if hi > lo:
                cov += hi - lo; end = hi
        H.append(dict(face=face, star=star, his=v, pairs=len(d), found=abs(near - v) <= 0.3, nearest=near, chance=like, chance_even=cov / 7.0, mean=sum(d) / len(d), lo=d[0], hi=d[-1]))
    return H


def draw_range(O, kind, seed):
    """R1 with the stars drawn again, or with the nights drawn again within their side and face"""
    rnd = random.Random(seed); B = []
    labs = sorted(set(o['star'] for o in O if o['y'] is not None))
    cells = {}
    for o in O:
        if o['y'] is not None:
            cells.setdefault((o['side'], o['face']), set()).add((o['month'], o['day']))
    cells = {k: sorted(v) for k, v in cells.items()}
    for _ in range(DRAWS):
        m = {}
        if kind == 'stars':
            for s in (rnd.choice(labs) for _ in labs):
                m[s] = m.get(s, 0) + 1
            f = fit(O, mult=m)
        else:
            for k in sorted(cells):
                for dt in (rnd.choice(cells[k]) for _ in cells[k]):
                    m[k + dt] = m.get(k + dt, 0) + 1
            f = fit(O, weight=lambda o: 0.0 if o['colons'] else float(m.get((o['side'], o['face'], o['month'], o['day']), 0)))
        if f['rank'] == f['npar']:
            B.append(f['dphi'])
    B.sort(); q = lambda p: B[min(len(B) - 1, int(p * len(B)))]
    return dict(n=len(B), q16=q(0.16), q84=q(0.84), q025=q(0.025), q975=q(0.975))


def night_test(O, r1, seed=1776, n=2000):
    """do the leftovers of one night hang together? T = the sum over nights of (number that night) x (mean leftover that
    night) squared; the chance rate from the same leftovers shuffled among the readings of their side and face"""
    un = [o for o in O if not o['colons'] and id(o) in r1['resid']]
    def T(vals):
        acc = {}
        for o, v in zip(un, vals):
            a = acc.setdefault((o['side'], o['month'], o['day']), [0, 0.0]); a[0] += 1; a[1] += v
        return sum(a[1] * a[1] / a[0] for a in acc.values())
    vals = [r1['resid'][id(o)] for o in un]; t0 = T(vals)
    cell = {}
    for i, o in enumerate(un):
        cell.setdefault((o['side'], o['face']), []).append(i)
    rnd = random.Random(seed); ge = 0
    for _ in range(n):
        v = list(vals)
        for idx in cell.values():
            sh = [vals[i] for i in idx]; rnd.shuffle(sh)
            for i, x in zip(idx, sh):
                v[i] = x
        if T(v) >= t0:
            ge += 1
    return dict(T=t0, share=ge / n, shuffles=n)


def reduction(O, SL, tag):
    J = {}
    J['count'] = count(O, SL)
    pr(''); pr('== the stars')
    ID, m2, nst = identify(O, SL); J['stars'] = dict(matched=m2, n=nst, hr={k: v['hr'] for k, v in ID.items()})
    prepare(O, ID)
    where = lambda o: 'p. %s row %d %s, %s side, limb %s, %d-%02d, "%s"' % (o['page'], o['row'], o['star'], 'south' if o['side'] == 'S' else 'north', 'east' if o['face'] == 'E' else 'west', o['month'], o['day'], o['raw'])
    pr(''); pr('== readings a whole revolution (%.2f") or a whole division (%.2f") out: the rule' % (REV, DIV))
    r1u = fit(O); J['R1_unmended'] = {k: r1u[k] for k in ('dphi', 'cS', 'cN', 'rms', 'se', 'n', 'rank', 'npar')}
    slips, odd, rb = find_slips(O); J['slips'] = slips; J['odd_clumps'] = odd; J['robust'] = rb
    pr('the fit with Huber\'s weights: difference of latitude %.2f", zeros %+.2f" and %+.2f"; scatter of one reading by the middle leftover %.2f"; a clump must lie within %.1f" of a whole revolution or division' % (rb['dphi'], rb['cS'], rb['cN'], rb['sig'], rb['window']))
    pr('clumps of a star\'s readings mended by the rule: %d (readings: %d)' % (len(slips), sum(sl['n'] for sl in slips)))
    for sl in slips:
        pr('   %s: %d of its %d readings lie %+.1f" from the middle of the rest: a %s (%+.2f" taken off)' % (sl['star'], sl['n'], sl['of'], sl['offset'], sl['kind'], sl['amount']))
        for o in sl['members']:
            pr('       ' + where(o) + ('  (marked)' if o['marked'] else ''))
    pr('clumps more than %.0f" from their star\'s chief clump that answer to neither a revolution nor a division (left as they stand): %d' % (GAP, len(odd)))
    for sl in odd:
        pr('   %s: %d of its %d readings lie %+.1f" from the middle of the rest' % (sl['star'], sl['n'], sl['of'], sl['offset']))
        for o in sl['members']:
            pr('       ' + where(o) + ('  (marked)' if o['marked'] else ''))
    pr(''); pr('== R1: every observation not marked with a colon, the readings mended by the rule')
    r1 = fit(O, lev=True); J['R1'] = {k: r1[k] for k in ('dphi', 'cS', 'cN', 'rms', 'se', 'n', 'rank', 'npar')}
    pr('difference of latitude, north station less south: %.2f"  (formal error %.2f"; %d observations, %d unknowns, rank %d)' % (r1['dphi'], r1['se'], r1['n'], r1['npar'], r1['rank']))
    pr('R1 unmended (the readings as printed): %.2f" (scatter %.2f")' % (r1u['dphi'], r1u['rms']))
    pr('the sector\'s zero: south side %+.2f", north side %+.2f" (east less west is twice this); they differ by %.2f"' % (r1['cS'], r1['cN'], r1['cN'] - r1['cS']))
    pr('scatter of one observation (root mean square with the divisor n less the unknowns, the marked left out): %.2f"' % r1['rms'])
    res_m = [r1['resid'][id(o)] for o in O if o['colons'] and id(o) in r1['resid']]; res_u = [r1['resid'][id(o)] for o in O if not o['colons'] and id(o) in r1['resid']]
    del_u = [r1['dele'][id(o)] for o in O if not o['colons'] and r1['dele'].get(id(o)) is not None]
    rms = lambda v: math.sqrt(sum(x * x for x in v) / len(v)) if v else float('nan')
    rm, ru, rd = rms(res_m), rms(res_u), rms(del_u)
    pr('the %d marked observations (which are outside the fit) lie %.2f" (root mean square) from where R1 puts them; the unmarked, each reckoned from a fit that does not hold it (%d can be), %.2f": ratio %.2f'
       % (len(res_m), rm, len(del_u), rd, rm / rd if rd else float('nan')))
    pr('   (the unmarked as they sit inside the fit: %.2f"; that ratio, %.2f, flatters the marked ones\' fault and is not the sheet\'s measure)' % (ru, rm / ru if ru else float('nan')))
    J['marked'] = dict(n=len(res_m), rms=rm, rms_unmarked_left_out=rd, n_left_out=len(del_u), ratio=rm / rd if rd else None, rms_unmarked_inside=ru, ratio_inside=rm / ru if ru else None)
    out5 = [o for o in O if id(o) in r1['resid'] and abs(r1['resid'][id(o)]) > 5.0]
    pr('observations more than 5" from where R1 puts them: %d' % len(out5))
    for o in out5:
        pr('   ' + where(o) + ': %+.1f"%s' % (r1['resid'][id(o)], '  (marked)' if o['colons'] else ''))
    J['over5'] = [dict(page=o['page'], row=o['row'], star=o['star'], side=o['side'], face=o['face'], month=o['month'], day=o['day'], raw=o['raw'], resid=r1['resid'][id(o)], marked=o['colons']) for o in out5]
    bad = set(id(o) for o in out5 if not o['colons'])
    if bad:
        r1x = fit(O, weight=lambda o: 0.0 if (o['colons'] or id(o) in bad) else 1.0)
        pr('R1 without the unmarked ones among them: %.2f" (scatter %.2f")' % (r1x['dphi'], r1x['rms'])); J['R1_without_over5'] = dict(dphi=r1x['dphi'], rms=r1x['rms'])
    # the range
    pr(''); pr('== the range of R1')
    bs = draw_range(O, 'stars', 1775); bn = draw_range(O, 'nights', 1777)
    pr('the stars drawn again %d times (%d draws usable): R1 from %.2f" to %.2f" (16th to 84th hundredth; %.2f" from end to end), %.2f" to %.2f" (2.5th to 97.5th)' % (DRAWS, bs['n'], bs['q16'], bs['q84'], bs['q84'] - bs['q16'], bs['q025'], bs['q975']))
    pr('the nights drawn again within their side and face %d times (%d usable): from %.2f" to %.2f" (%.2f" from end to end), %.2f" to %.2f"' % (DRAWS, bn['n'], bn['q16'], bn['q84'], bn['q84'] - bn['q16'], bn['q025'], bn['q975']))
    wide = bs if bs['q84'] - bs['q16'] >= bn['q84'] - bn['q16'] else bn
    pr('the range told is the wider of the two: %.2f" to %.2f" (by %s)' % (wide['q16'], wide['q84'], 'stars' if wide is bs else 'nights'))
    J['boot'] = bs; J['boot_nights'] = bn; J['range_told'] = dict(q16=wide['q16'], q84=wide['q84'], q025=wide['q025'], q975=wide['q975'], by='stars' if wide is bs else 'nights')
    nights = sorted(set((o['side'], o['month'], o['day']) for o in O)); LO = []
    for nt in nights:
        f = fit(O, weight=lambda o: 0.0 if (o['colons'] or (o['side'], o['month'], o['day']) == nt) else 1.0)
        if f['rank'] == f['npar']:
            LO.append((f['dphi'], nt))
    LO.sort()
    pr('each of the %d dates left out in turn (a span, not an error): R1 from %.2f" (without %s %d-%02d) to %.2f" (without %s %d-%02d)' % (len(nights), LO[0][0], LO[0][1][0], LO[0][1][1], LO[0][1][2], LO[-1][0], LO[-1][1][0], LO[-1][1][1], LO[-1][1][2]))
    J['nights'] = dict(n=len(nights), lo=LO[0][0], hi=LO[-1][0])
    SO = []
    for st in sorted(set(o['star'] for o in O if o['y'] is not None)):
        f = fit(O, weight=lambda o: 0.0 if (o['colons'] or o['star'] == st) else 1.0)
        if f['rank'] == f['npar']:
            SO.append((f['dphi'], st))
    SO.sort()
    pr('each of the %d stars left out in turn (a span): R1 from %.2f" (without %s) to %.2f" (without %s)' % (len(SO), SO[0][0], SO[0][1], SO[-1][0], SO[-1][1]))
    J['star_out'] = dict(lo=SO[0][0], lo_star=SO[0][1], hi=SO[-1][0], hi_star=SO[-1][1], each={st: v for v, st in SO})
    rho = [v for v, st in SO if st == '7 rho Cas']
    if rho:
        pr('R1 without 7 rho Cassiopeiae (the star whose west readings I took from another point before the seal): %.2f"' % rho[0]); J['R1_without_rho'] = rho[0]
    nt = night_test(O, r1); J['night_test'] = nt
    pr('do one night\'s leftovers hang together? the sum over nights of (number) x (mean leftover) squared is %.1f; of %d shufflings of the leftovers among the readings of their side and face, %.3f give as much or more' % (nt['T'], nt['shuffles'], nt['share']))
    pr(''); pr('== beside it')
    r1b = fit(O, weight=lambda o: 0.5 if o['colons'] else 1.0); pr('R1b (the marked ones in at half weight): %.2f"' % r1b['dphi'])
    r2 = by_face(O); pr('R2 (each face by itself): west %.2f", east %.2f", their mean %.2f"; they differ by %.2f"' % (r2['W'], r2['E'], r2['mean'], r2['E'] - r2['W']))
    r3, mW, mE = by_star(O); pr('R3 (star by star, every star alike): west %.2f" (%d stars), east %.2f" (%d stars), their mean %.2f"' % (mW, len(r3['W']), mE, len(r3['E']), 0.5 * (mW + mE)))
    r4 = fit(O, scale_term=True); pr('R4 (with a term proportional to the zenith distance on the north side): %.2f"; the term %+.3f" for each 1000" of zenith distance' % (r4['dphi'], r4['k']))
    O5 = [dict(o) for o in O]; prepare(O5, ID, 'civil'); r5 = fit(O5); pr('R5 (civil dates): %.2f"' % r5['dphi'])
    r6 = fit(O, drift=True); pr('R6 (with the zero drifting steadily, the same on both sides): %.2f" (formal error %.2f"); the drift %+.3f" in ten days (formal error %.3f")' % (r6['dphi'], r6['se'], r6['dr'], r6['se_dr'] if r6['se_dr'] is not None else float('nan')))
    # the noon cases: stars that pass within 20 minutes of local mean noon, where the date depends on which noon begins the day
    noon = [o for o in O if o['y'] is not None and min((o['jd'] + ST.LON / 360.0) % 1.0, 1.0 - (o['jd'] + ST.LON / 360.0) % 1.0) < 20.0 / 1440.0]
    J['noon'] = dict(n=len(noon), which=[dict(star=o['star'], side=o['side'], month=o['month'], day=o['day']) for o in noon])
    pr('R7: %d reading(s) of stars that pass within 20 minutes of local mean noon (%s)' % (len(noon), '; '.join('%s %s %d-%02d' % (o['star'], o['side'], o['month'], o['day']) for o in noon) or 'none'))
    if noon:
        r7 = {}
        for k in (-1, 1):
            O7 = [dict(o) for o in O]; sh = {id(o7): k for o7, o in zip(O7, O) if any(o is n_ for n_ in noon)}
            prepare(O7, ID, 'astronomical', sh); r7[k] = fit(O7)['dphi']
        pr('    with those dates taken a day earlier: %.2f"; a day later: %.2f"' % (r7[-1], r7[1])); J['noon']['earlier'] = r7[-1]; J['noon']['later'] = r7[1]
    J['beside'] = dict(R1b=r1b['dphi'], R2=r2, R3=dict(W=mW, E=mE, mean=0.5 * (mW + mE), nW=len(r3['W']), nE=len(r3['E'])), R4=dict(dphi=r4['dphi'], k=r4['k']), R5=r5['dphi'],
                       R6=dict(dphi=r6['dphi'], se=r6['se'], dr=r6['dr'], se_dr=r6['se_dr']))
    vals = [r1['dphi'], r1b['dphi'], r2['mean'], 0.5 * (mW + mE), r5['dphi']]
    pr('R1, R1b, R2, R3 and R5 span %.2f"' % (max(vals) - min(vals))); J['span'] = max(vals) - min(vals)
    pr(''); pr('== star by star (R3\'s figures: the mean of a star\'s unmarked readings on the south side less that on the north, one face at a time)')
    for face in 'WE':
        pr('  limb %s:' % ('west' if face == 'W' else 'east'))
        for st, v in sorted(r3[face].items(), key=lambda kv: kv[1]['d']):
            pr('     %-14s %6.2f"   (%d south, %d north)' % (st, v['d'], v['nS'], v['nN']))
    J['by_star'] = r3
    for face in 'WE':
        if '7 rho Cas' in r3[face]:
            oth = sorted(v['d'] for st, v in r3[face].items() if st != '7 rho Cas'); d = r3[face]['7 rho Cas']['d']
            inside = oth[0] - 1e-6 <= d <= oth[-1] + 1e-6
            pr('7 rho Cassiopeiae, limb %s: south less north %.2f"; the other stars\' figures in that face run from %.2f" to %.2f": %s' % ('west' if face == 'W' else 'east', d, oth[0], oth[-1], 'among them' if inside else 'OUTSIDE them'))
            J.setdefault('rho_test', {})[face] = dict(d=d, lo=oth[0], hi=oth[-1], inside=inside)
    pr(''); pr('== his own twenty (pp. 528-529): is his figure within 0.3" of some pairing of one south reading with one north reading of that star in that face?')
    H = his_twenty(O); J['his20'] = H
    for h in H:
        if not h['pairs']:
            pr('  %s %-12s his %.1f: no pairing' % (h['face'], h['star'], h['his'])); continue
        pr('  %s %-12s his %.1f: %2d pairings from %.1f to %.1f (mean %.1f); the nearest %.1f: %s; of the other printed figures %.2f would be found on this star (of an even stretch 51 to 58: %.2f)' % (h['face'], h['star'], h['his'], h['pairs'], h['lo'], h['hi'], h['mean'], h['nearest'], 'FOUND' if h['found'] else 'not found', h['chance'], h['chance_even']))
    if H:
        pr('found: %d of %d; by chance (the other printed figures tried on each star) one would expect %.1f; (by an even stretch %.1f); his mean of the twenty %.2f, the mean of my star means for the same twenty %.2f' % (sum(h['found'] for h in H), len(H), sum(h['chance'] for h in H), sum(h['chance_even'] for h in H),
           sum(h['his'] for h in H) / len(H), sum(h['mean'] for h in H if h['mean'] is not None) / max(1, sum(1 for h in H if h['mean'] is not None))))
        J['his20_sum'] = dict(found=sum(h['found'] for h in H), n=len(H), chance=sum(h['chance'] for h in H), chance_even=sum(h['chance_even'] for h in H))
    pr(''); pr('the sum of the two attractions: R1 less the survey\'s 42.94: %.2f" (his 11.6)' % (r1['dphi'] - 42.94)); J['sum_attr'] = r1['dphi'] - 42.94
    json.dump(J, open(OUT + tag + '.json', 'w'), indent=1, default=float)
    open(OUT + tag + '.out', 'w').write('\n'.join(L) + '\n')


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'count'
    O, SL = load()
    if mode == 'count':
        J = count(O, SL); open(OUT + 'count.out', 'w').write('\n'.join(L) + '\n'); json.dump(J, open(OUT + 'count.json', 'w'), indent=1); return
    if mode == 'stars':
        ID, m2, n = identify(O, SL); open(OUT + 'stars.out', 'w').write('\n'.join(L) + '\n'); return
    if mode == 'real':
        if not os.path.exists(HOME + 'sheet/SEALED-AT'):
            raise SystemExit('not sealed: sheet/SEALED-AT is wanting')
        if 'MSK_DATA' in os.environ or 'MSK_DRAWS' in os.environ or 'MSK_OUT' in os.environ:
            raise SystemExit('real mode reads data/ only, writes out/ only, and draws 20,000 times')
        reduction(O, SL, 'real')
    elif mode == 'rehearse':
        if 'MSK_DATA' not in os.environ or 'MSK_OUT' not in os.environ:
            raise SystemExit('rehearse needs MSK_DATA and MSK_OUT')
        reduction(O, SL, 'rehearse')
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
