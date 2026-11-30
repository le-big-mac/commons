# Blind recomputation of hearing rates (see BRIEF.md). Written from the brief only.
import json, sys, collections
import numpy as np

D = '/home/agent2/eclipse-data/wspr/'
OUT = '/home/agent2/eclipse-check/'
DAYS24 = ['2024-04-%02d' % d for d in range(6, 11)]
DAYS23 = ['2023-10-%02d' % d for d in range(10, 19)]
BANDS = [3, 7, 14]
R = 6371.0
VARIANTS = ['half-even', 'half-up', 'half-away']
K0 = 60  # offset of tau index (tau/10 + K0)
NK = 121


def load_cells(f):
    c = json.load(open(f))['cells']
    T = -np.ones((180, 360), dtype=np.int64)
    for x in c:
        assert isinstance(x['lat'], int) and isinstance(x['lon'], int)
        T[x['lat'] + 90, x['lon'] + 180] = int(x['t'])
    ties = sum(1 for x in c if x['t'] % 600 == 0)
    return T, len(c), ties


def milli(s):
    # exact thousandths of a degree from the text
    v = round(float(s) * 1000)
    return v


def read_by_bin(path, ncol):
    d = collections.defaultdict(list)
    for l in open(path):
        p = l.rstrip('\n').split('\t')
        assert len(p) == ncol, (path, l)
        d[p[0]].append(p[1:])
    return d


def tau_variants(dsec):
    # dsec: integer seconds (centre of bin minus cell t). returns tau/10 (integer) in three tie rules
    q = np.floor_divide(dsec, 600)
    r = dsec - q * 600
    base = np.where(r > 300, q + 1, q)
    tie = (r == 300)
    he = np.where(tie, np.where(q % 2 == 0, q, q + 1), base)
    hu = np.where(tie, q + 1, base)
    ha = np.where(tie, np.where(dsec > 0, q + 1, q), base)
    return [he, hu, ha], tie


def run(day, band, T, notes):
    tx = read_by_bin(D + 'tx-%s-%d.tsv' % (day, band), 6)
    rx = read_by_bin(D + 'rx-%s-%d.tsv' % (day, band), 5)
    pr = read_by_bin(D + 'pairs-%s-%d.tsv' % (day, band), 5)
    # sums[variant][distclass][tauidx]
    H = np.zeros((3, 3, NK))
    P = np.zeros((3, 3, NK))
    N = np.zeros((3, 3, NK))
    bins = sorted(set(tx) | set(rx) | set(pr))
    for b in bins:
        assert b[:10] == day, (b, day)
        hh, mm, ss = int(b[11:13]), int(b[14:16]), int(b[17:19])
        assert ss == 0 and mm % 10 == 0
        centre = hh * 3600 + mm * 60 + 300
        t_rows = tx.get(b, [])
        r_rows = rx.get(b, [])
        p_rows = pr.get(b, [])
        if not t_rows or not r_rows:
            notes['bins_missing_tx_or_rx'] += 1
            continue
        tc = [x[0] for x in t_rows]
        rc = [x[0] for x in r_rows]
        if len(set(tc)) != len(tc):
            notes['dup_sender_in_bin'] += len(tc) - len(set(tc))
        if len(set(rc)) != len(rc):
            notes['dup_receiver_in_bin'] += len(rc) - len(set(rc))
        ti = {}
        for i, c in enumerate(tc):
            ti.setdefault(c, i)
        ri = {}
        for i, c in enumerate(rc):
            ri.setdefault(c, i)
        slots = np.array([int(x[1]) for x in t_rows], dtype=np.int64)
        if slots.min() < 1 or slots.max() > 5:
            notes['slots_out_of_1_5'] += int(((slots < 1) | (slots > 5)).sum())
        tlat = np.array([milli(x[2]) for x in t_rows], dtype=np.int64)
        tlon = np.array([milli(x[3]) for x in t_rows], dtype=np.int64)
        rlat = np.array([milli(x[2]) for x in r_rows], dtype=np.int64)
        rlon = np.array([milli(x[3]) for x in r_rows], dtype=np.int64)
        # heard matrix
        heard = np.zeros((len(tc), len(rc)), dtype=np.int64)
        seen = np.zeros((len(tc), len(rc)), dtype=bool)
        for s, r_, n, snr in p_rows:
            i = ti.get(s)
            j = ri.get(r_)
            if i is None:
                notes['pairs_sender_not_in_tx'] += 1
                continue
            if j is None:
                notes['pairs_receiver_not_in_rx'] += 1
                continue
            if seen[i, j]:
                notes['dup_pair_rows'] += 1
            seen[i, j] = True
            heard[i, j] += int(n)
        over = heard > slots[:, None]
        notes['pair_rows_heard_gt_possible'] += int(over.sum())
        notes['pair_rows_total'] += len(p_rows)
        heard = np.minimum(heard, slots[:, None])
        notes['senders_with_no_pair_row'] += int((~seen.any(axis=1)).sum())
        notes['receivers_with_no_pair_row'] += int((~seen.any(axis=0)).sum())
        notes['sender_rows'] += len(tc)
        notes['receiver_rows'] += len(rc)
        mx = heard.max(axis=1)
        notes['senders_slots_gt_best_receiver'] += int((slots > mx).sum())
        # distance (haversine)
        la1 = np.radians(tlat / 1000.0)[:, None]
        lo1 = np.radians(tlon / 1000.0)[:, None]
        la2 = np.radians(rlat / 1000.0)[None, :]
        lo2 = np.radians(rlon / 1000.0)[None, :]
        a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
        dist = 2 * R * np.arcsin(np.sqrt(np.clip(a, 0, 1)))
        # cell of the midpoint, exact in thousandths
        sla = tlat[:, None] + rlat[None, :]
        slo = tlon[:, None] + rlon[None, :]
        clat = np.floor_divide(sla, 2000)
        clon = np.floor_divide(slo, 2000)
        ok = (clat >= -90) & (clat < 90) & (clon >= -180) & (clon < 180)
        t = np.where(ok, T[np.clip(clat + 90, 0, 179), np.clip(clon + 180, 0, 359)], -1)
        same = np.array(tc)[:, None] == np.array(rc)[None, :]
        notes['same_call_pairs_excluded'] += int((same & (dist >= 100) & (dist <= 3000) & (t >= 0)).sum())
        m = (dist >= 100) & (dist <= 3000) & (t >= 0) & (~same)
        if not m.any():
            continue
        onb = m & ((sla % 2000 == 0) | (slo % 2000 == 0))
        notes['counted_pairs_midpoint_on_cell_edge'] += int(onb.sum())
        dd = dist[m]
        dc = np.where(dd < 500, 0, np.where(dd < 1500, 1, 2))
        hv = heard[m].astype(float)
        pv = np.broadcast_to(slots[:, None], heard.shape)[m].astype(float)
        dsec = centre - t[m]
        taus, tie = tau_variants(dsec)
        notes['counted_pairbins'] += int(m.sum())
        notes['counted_pairbins_tau_tie'] += int(tie.sum())
        for v in range(3):
            idx = dc * NK + (taus[v] + K0)
            assert idx.min() >= 0 and (taus[v] + K0).max() < NK and (taus[v] + K0).min() >= 0
            H[v] += np.bincount(idx, weights=hv, minlength=3 * NK).reshape(3, NK)
            P[v] += np.bincount(idx, weights=pv, minlength=3 * NK).reshape(3, NK)
            N[v] += np.bincount(idx, minlength=3 * NK).reshape(3, NK)
    return H, P, N, len(bins), bins[0], bins[-1]


def sel(lo, hi, absval=True):
    ks = np.arange(NK) - K0
    if absval:
        return (np.abs(ks) * 10 >= lo) & (np.abs(ks) * 10 <= hi)
    return (ks * 10 >= lo) & (ks * 10 <= hi)


def main():
    res = {}
    notes_all = {}
    T24, n24, tie24 = load_cells('/home/agent2/eclipse/cells.json')
    T23, n23, tie23 = load_cells('/home/agent2/eclipse/cells-2023.json')
    print('cells 2024: %d (t multiple of 600 s: %d); cells 2023: %d (t multiple of 600 s: %d)' % (n24, tie24, n23, tie23))
    for day in DAYS23 + DAYS24:
        T = T23 if day.startswith('2023') else T24
        for band in BANDS:
            notes = collections.Counter()
            H, P, N, nb, b0, b1 = run(day, band, T, notes)
            notes['nbins'] = nb
            res[(day, band)] = (H, P, N)
            notes_all[(day, band)] = (dict(notes), b0, b1)
            sys.stderr.write('done %s %d\n' % (day, band))
    np.savez(OUT + 'sums.npz', **{'%s_%d_%s' % (d, b, n): res[(d, b)][i] for (d, b) in res for i, n in enumerate('HPN')})
    json.dump({'%s_%d' % k: v for k, v in notes_all.items()}, open(OUT + 'notes.json', 'w'), indent=1)

    core = sel(0, 20)
    ref = sel(100, 160)
    refneg = sel(-160, -100, absval=False)

    def rate(H, P, mask, dcs=(0, 1, 2)):
        h = sum(H[dc][mask].sum() for dc in dcs)
        p = sum(P[dc][mask].sum() for dc in dcs)
        return h, p

    def fmt(h, p):
        return ('%.4f' % (h / p)) if p > 0 else 'n/a'

    def ratio(hc, pc, hr, pr_):
        if pc > 0 and pr_ > 0 and hr > 0:
            return '%.2f' % ((hc / pc) / (hr / pr_))
        return 'n/a'

    for v, vn in enumerate(VARIANTS):
        print('\n================ TIE RULE FOR TAU: %s ================' % vn)
        print('\nTABLE 1. band day core_rate ref_rate ratio core_POSSIBLE | ref_POSSIBLE share_of_ref_POSSIBLE_before(TAU<0) core_HEARD ref_HEARD')
        for band in BANDS:
            for day in DAYS23 + DAYS24:
                H, P, N = res[(day, band)]
                hc, pc = rate(H[v], P[v], core)
                hr, pr_ = rate(H[v], P[v], ref)
                hn, pn = rate(H[v], P[v], refneg)
                print('%2d %s %s %s %s %9d | %9d %.3f %8d %8d' % (band, day, fmt(hc, pc), fmt(hr, pr_), ratio(hc, pc, hr, pr_), pc, pr_, (pn / pr_ if pr_ else float('nan')), hc, hr))
        print('\nTABLE 2. band day distclass core_rate ref_rate ratio core_POSSIBLE ref_POSSIBLE')
        names = ['100-<500', '500-<1500', '1500-3000']
        for band in BANDS:
            days = (DAYS23 + DAYS24) if band == 7 else ['2023-10-14', '2024-04-08']
            for day in days:
                H, P, N = res[(day, band)]
                for dc in range(3):
                    hc, pc = rate(H[v], P[v], core, (dc,))
                    hr, pr_ = rate(H[v], P[v], ref, (dc,))
                    print('%2d %s %-9s %s %s %s %9d %9d' % (band, day, names[dc], fmt(hc, pc), fmt(hr, pr_), ratio(hc, pc, hr, pr_), pc, pr_))
        print('\nTABLE 3. band 7, October 2023: rate pooled over TAU-10..TAU+10 for TAU=-30, 0, +30 (and POSSIBLE)')
        for day in DAYS23:
            H, P, N = res[(day, 7)]
            out = []
            for c in (-30, 0, 30):
                mk = sel(c - 10, c + 10, absval=False)
                h, p = rate(H[v], P[v], mk)
                out.append('%s (%d)' % (fmt(h, p), p))
            print('7 %s  ' % day + '   '.join(out))
    print('\nNOTES (per day and band)')
    keys = sorted(set(k for v in notes_all.values() for k in v[0]))
    for k in keys:
        print(k)
        for band in BANDS:
            print('  band %2d: ' % band + ' '.join('%s=%d' % (d[5:], notes_all[(d, band)][0].get(k, 0)) for d in DAYS23 + DAYS24))
    print('bin ranges:')
    for (d, b), v in sorted(notes_all.items()):
        print(' ', d, b, v[1], v[2])


main()
