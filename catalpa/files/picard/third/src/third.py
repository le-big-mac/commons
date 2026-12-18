#!/usr/bin/env python3
"""Picard's lines (1669-70) beside the survey of 1740 (Cassini de Thury and La Caille; the book of 1744), and both
beside Delambre's (1792-98). The table told is fixed in sheet/expectations-third.md (five items and one forecast).
usage: third.py check   the print of 1744 held to itself, and their network from their own angles
       third.py real    the five items and the forecast line (refuses unless sheet/SEALED-AT stands and holds)
Yardstick for Picard's toise: Cassini's dig, 5657 t 2 p 8 po for his 5663 = 0.999019.
Parts in 10,000: minus = Picard's line too long."""
import os, sys, re, math, glob
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
P0 = os.path.expanduser('~/picard/'); H = P0 + 'third/'
sys.path.insert(0, P0 + 'src'); sys.path.insert(0, P0 + 'next/src')
import selfcheck as SC, net, picard, delambre
CASS = (5657 + 2 / 6 + 8 / 72) / 5663.0
FR = {'-': 0.0, '1/4': 0.25, '1/2': 0.5, '3/4': 0.75, '1/3': 1 / 3.0, '2/3': 2 / 3.0,
      # a fraction that neither typist could read to the end: the middle of what it can be (never more than a quarter of a toise out)
      '1/?': 0.375, '?/3': 0.5, '?/4': 0.5, '?/?': 0.5, '2/?': 2 / 3.0, '3/?': 0.75}
# the survey of 1740's station -> Picard's letter, Delambre's station, and by whose word it is the same mark
MARK = {'brie': ('C', 'brie'), 'montlhery': ('D', None), 'montmartre': ('P', None), 'montjai': ('F', None), 'dammartin': ('H', None),
        'stchristophe': ('Q', 'saint-christophe'), 'clermont': ('I', 'clermont'), 'jonquieres': ('K', 'jonquieres'),
        'coivrel': ('L', 'coivrel'), 'sourdon': ('N', 'sourdon'), 'amiens': ('V', 'amiens')}
NORTH5 = [('clermont', 'jonquieres'), ('jonquieres', 'coivrel'), ('clermont', 'coivrel'), ('coivrel', 'sourdon'), ('clermont', 'sourdon')]


def nrm(s): return re.sub(r'[^a-z]', '', s.lower().replace('ſ', 's')).replace('f', 's')


def key(name):
    n = nrm(name)
    # a mill, a castle or a chapel named after a station's town is another point; the only mill that is a station is Jonquieres
    if 'jonquieres' not in n and any(n.startswith(pre) for pre in ('moulinde', 'moulindu', 'mde', 'mdu', 'chateaude', 'chde', 'chapellede')): return '~' + n
    for sub, k in (('jonquieres', 'jonquieres'), ('coyvrel', 'coivrel'), ('coivrel', 'coivrel'), ('clermont', 'clermont'), ('sourdon', 'sourdon'),
                   ('noyers', 'noyers'), ('dammartin', 'dammartin'), ('amiens', 'amiens'), ('lihons', 'lihons'), ('villersbretonneux', 'villersbretonneux'),
                   ('christophe', 'stchristophe'), ('montmartre', 'montmartre'), ('montlhery', 'montlhery'), ('montlheri', 'montlhery'), ('montjai', 'montjai'), ('montjay', 'montjai')):
        if sub in n: return k
    if n == 'brie': return 'brie'
    if n in ('smartin', 'saintmartin', 'smartindutertre', 'saintmartindutertre', 'stmartin', 'stmartindutertre'): return 'stmartin'
    for pre in ('moulinde', 'moulindu', 'mde', 'mdu', 'clocherde', 'clocherdu', 'clde', 'cldu', 'tourde', 'chapellede', 'la', 'le'):
        if n.startswith(pre) and len(n) > len(pre) + 3: n = n[len(pre):]; break
    return '~' + n


def dms(cell):
    p = cell.split()
    if len(p) < 3 or '?' in cell: return None
    try:
        s = float(p[2].replace(',', '.'))
        if len(p) > 3 and '/' in p[3]: a, b = p[3].split('/'); s += float(a) / float(b)
        return float(p[0]) + float(p[1]) / 60 + s / 3600
    except ValueError: return None


SPLIT = re.compile(r"^(?:De la|De l'|Du|Des|De)\s+(.+?)\s+(?:a la|à la|a l'|à l'|aux|au|a|à)\s+(.+)$", re.I)


def ends(words):
    m = SPLIT.match(words.strip())
    return (key(m.group(1)), key(m.group(2))) if m else None


def read_pages():
    """triangles of the second part's list; triangles and lines of the first part's tables"""
    TR = []; LINES = []
    for f in sorted(glob.glob(H + 'data/c1744/*.txt')):
        pg = os.path.basename(f)[:-4]; cur = None; head = ''
        for l in open(f, encoding='utf-8'):
            c = [x.strip() for x in l.rstrip('\n').split('|')]
            if c[0] == 'T': head = c[1]; cur = None
            elif c[0] == 'A':
                if cur is None or cur['sides'] or len(cur['ang']) == 3: cur = dict(page=pg, head=head, ang=[], sides=[]); TR.append(cur); head = ''
                if pg.startswith('f'): cur['ang'].append((key(c[1]), dms(c[2]) if c[2] != '-' else None, dms(c[3]) if len(c) > 3 and c[3] != '-' else None, c[1]))
                else: cur['ang'].append((key(c[1]), dms(c[2]), None, c[1]))
            elif c[0] == 'S' and cur is not None:
                e = ends(c[1]); whole = c[2].replace(' ', '')
                if ',' in whole: val = float(whole.replace(',', '.')) if '?' not in whole else None
                else: val = (float(whole) + FR[c[3]]) if ('?' not in whole and c[3] in FR) else None
                cur['sides'].append((e, val, c[1], c[2] + ' ' + c[3]))
            elif c[0] == 'ROW':
                e = ends(c[1]); v = c[2].split()[0] if len(c) > 2 and c[2].split() else ''
                try: val = float(v.replace(',', '.'))
                except ValueError: val = None
                LINES.append((pg, e, val, c[1], c[2:]))
    return TR, LINES


def selfcheck(TR, out):
    out('1. THE PRINT HELD TO ITSELF: every typed triangle (angles as printed; the corrections after them left aside)')
    n3 = ok = 0; ns = oks = 0; bad = []
    for t in TR:
        col = 2 if t['page'].startswith('f') and all(a[2] is not None for a in t['ang']) and not all(a[1] is not None for a in t['ang']) else 1
        A = [a[col] for a in t['ang']]
        if len(A) != 3 or any(a is None for a in A): bad.append('   %s %s: not three readable angles' % (t['page'], ' / '.join(a[3] for a in t['ang']))); continue
        n3 += 1; s = sum(A)
        if abs(s - 180) * 60 <= 1.0: ok += 1
        else: bad.append('   %s %s: the angles add to %.4f' % (t['page'], ' / '.join(a[3] for a in t['ang']), s))
        K = [a[0] for a in t['ang']]; S = {}
        for e, val, words, raw in t['sides']:
            # the list's layout: each of the two lines runs from one of the first two places to the third
            if e is not None and e[0] in K[:2] and e[1] not in K: e = (e[0], K[2])
            if e is None or val is None or e[0] not in K or e[1] not in K or e[0] == e[1]: bad.append('   %s "%s" %s: not judged (the ends or the figure not read)' % (t['page'], words, raw)); continue
            opp = [k for k in K if k not in e]
            if len(opp) != 1: continue
            S[frozenset(e)] = (val, A[K.index(opp[0])], words, raw)
        if len(S) == 2:
            (v1, a1, w1, r1), (v2, a2, w2, r2) = S.values(); ns += 1
            d = v1 - v2 * math.sin(math.radians(a1)) / math.sin(math.radians(a2))
            if abs(d) <= 1.5: oks += 1
            else: bad.append('   %s "%s" %s against "%s" %s by the sines of the opposite angles: %+.1f toises' % (t['page'], w1, r1, w2, r2, d))
    out('   triangles with three readable angles: %d; adding to 180 degrees within a minute: %d' % (n3, ok))
    out('   triangles with two printed sides read: %d; the two agreeing within 1.5 toises by the sines: %d' % (ns, oks))
    for b in bad: out(b)


def network(TR, out):
    R = {}
    for l in open(H + 'data/rough1740.tsv', encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t'); R[p[0]] = (float(p[1]), float(p[2]))
    obs = {}; printed = {}
    for t in TR:
        K = [a[0] for a in t['ang']]
        if len(K) == 3 and all(k in R for k in K) and len(set(K)) == 3:
            for i, a in enumerate(t['ang']):
                o = [k for k in K if k != a[0]]; kk = (a[0], frozenset(o))
                first = t['page'].startswith('f')
                v = a[1] if a[1] is not None else (a[2] if first else None)
                rank = 0 if (first and a[1] is not None) else (1 if not first else 2)      # observed angles of the first part first; then the list's; then corrected ones
                if v is None: continue
                if kk not in obs or rank < obs[kk][0]: obs[kk] = (rank, dict(v=a[0], a=o[0], b=o[1], deg=v, tag='%s %s' % (t['page'], '/'.join(K))))
        for e, val, words, raw in t['sides']:
            if e and val is not None and e[0] in R and e[1] in R and e[0] != e[1]: printed.setdefault(frozenset(e), []).append((val, t['page'], words, raw))
    O = [v[1] for v in obs.values()]
    bk = frozenset(('clermont', 'jonquieres'))
    if bk not in printed: raise SystemExit('no printed side Clermont-Jonquieres to set the size by')
    base = ('clermont', 'jonquieres', float(np.mean([p[0] for p in printed[bk]])))
    P, v, names, it = net.solve(O, net.start_from(R), base)
    worst = 0.0
    for seed in (1, 2, 3):
        P2, _, _, _ = net.solve(O, net.start_from(R, shake=2000.0, seed=seed), base)
        worst = max(worst, max(abs(np.hypot(*(P2[n] - P2['clermont'])) - np.hypot(*(P[n] - P['clermont']))) for n in names))
    out('\n2. THEIR NETWORK FROM THEIR OWN ANGLES (the first study\'s solver), set to size by Clermont-Jonquieres = %.2f toises (the mean of %d printed values)' % (base[2], len(printed[bk])))
    out('   stations %d (%s)' % (len(names), ', '.join(names)))
    out('   angles %d (observed ones of the first part %d, the list\'s %d, corrected ones where no other %d); leftovers: root mean square %.1f", largest %.1f"' % (len(O), sum(1 for x in obs.values() if x[0] == 0), sum(1 for x in obs.values() if x[0] == 1), sum(1 for x in obs.values() if x[0] == 2), math.sqrt(sum(x * x for x in v) / len(v)), max(abs(x) for x in v)))
    out('   three starts shaken by 2 km end within %.3f toises of the first in every distance from Clermont' % worst)
    if worst > 0.05: raise SystemExit('THE ADJUSTMENT DID NOT SETTLE')
    out('   every printed side between these stations beside the network (print less network, toises):')
    n = miss = 0
    for k, L in sorted(printed.items(), key=lambda kv: sorted(kv[0])):
        a, b = sorted(k)
        if a not in P or b not in P: continue
        d = float(np.hypot(*(P[a] - P[b])))
        for val, pg, words, raw in L:
            n += 1; miss += abs(val - d) > 3
            out('      %-46s %10.2f  %+6.2f   %s%s' % (words[:46], val, val - d, pg, '   <-- over 3 toises' if abs(val - d) > 3 else ''))
    out('   printed sides held: %d; missing by more than 3 toises: %d' % (n, miss))
    # a printed side that their own network contradicts by more than 3 toises is STARRED: not judged; the network's value stands in its place
    for k in list(printed):
        a, b = sorted(k)
        if a in P and b in P:
            d = float(np.hypot(*(P[a] - P[b]))); keep = [x for x in printed[k] if abs(x[0] - d) <= 3]
            if len(keep) != len(printed[k]): out('   STARRED, not judged: %s' % '; '.join('%s %.2f (%s)' % (x[2], x[0], x[1]) for x in printed[k] if abs(x[0] - d) > 3))
            if keep: printed[k] = keep
            else: del printed[k]
    return P, printed, base, n, miss


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'
    lines = []
    def out(s=''): print(s); lines.append(s)
    if mode == 'real':
        import subprocess
        if not (os.path.exists(H + 'sheet/SEALED-AT') and os.path.exists(H + 'sheet/SHA256SUMS-third')): raise SystemExit('NOT SEALED: no real run before the seal stands')
        c = subprocess.run(['sha256sum', '-c', '--quiet', H + 'sheet/SHA256SUMS-third'], capture_output=True, text=True)
        if c.returncode != 0: raise SystemExit('THE SEAL DOES NOT HOLD:\n' + c.stdout + c.stderr)
        out('the seal stands: ' + open(H + 'sheet/SEALED-AT').read().strip())
    TR, LINES = read_pages()
    out('typed pages: %d; triangles %d; lines of the first part\'s tables %d' % (len(glob.glob(H + 'data/c1744/*.txt')), len(TR), len(LINES)))
    selfcheck(TR, out)
    P, printed, base, n, miss = network(TR, out)
    if mode == 'check':
        open(H + 'data/check.out', 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); return
    if miss * 5 > n: raise SystemExit('STOP: more than one in five of the printed sides misses their own network by more than 3 toises')
    # ---------- Picard's networks and Delambre's table
    blocks, _ = SC.read(P0 + 'data/p1671'); allobs = net.observed(blocks); R0 = net.rough(P0 + 'data/rough-places.tsv'); pbase = net.printed_base(blocks)
    NETS = {}
    for name, drop in picard.DROP.items():
        o = [x for x in allobs if not any(set(d) == {x['v'], x['a'], x['b']} for d in drop)]
        NETS[name] = net.solve(o, net.start_from(R0), pbase)[0]
    PR = picard.sides_printed(blocks)
    S = delambre.table5()
    def en(st): return np.array([-S[st]['w'], -S[st]['s']])
    sig = en('jonquieres'); dam = en('dammartin'); dd = dam - sig; az = math.degrees(math.atan2(dd[0], dd[1])) - (251 + 7 / 60 + 5 / 3600)
    mill = sig + 7.0 * np.array([math.sin(math.radians(az)), math.cos(math.radians(az))])
    def dpos(k, how):
        st = MARK[k][1]
        if st is None: return None
        return mill if (k == 'jonquieres' and how == 'mill') else en(st)
    def d1740(a, b):
        k = frozenset((a, b))
        if k in printed: return float(np.mean([p[0] for p in printed[k]])), 'print (%s)' % ', '.join('%.2f' % p[0] for p in printed[k])
        if a in P and b in P: return float(np.hypot(*(P[a] - P[b]))), 'their network'
        return None, ''
    def parts(d, dn): return (d / dn / CASS - 1) * 1e4
    out('\n3. ITEM 1. PICARD\'S LINES AGAINST THE SURVEY OF 1740 (toises of 1740; parts in 10,000 against Cassini\'s dig; - : Picard too long)')
    out('   line                           1740        how                                  print     Q      H    ALL')
    keys = [k for k in MARK if k in P]; T1 = {}
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            d, how = d1740(a, b)
            if d is None: continue
            la, lb = MARK[a][0], MARK[b][0]; row = '   %-14s %-14s %10.2f  %-36s' % (a, b, d, how[:36]); r = {}
            pk = frozenset((la, lb))
            if pk in PR: r['print'] = parts(d, PR[pk][-1][1]); row += ' %+6.1f' % r['print']
            else: row += '      -'
            for nn in ('Q', 'H', 'ALL'):
                if la in NETS[nn] and lb in NETS[nn]: r[nn] = parts(d, float(np.hypot(*(NETS[nn][la] - NETS[nn][lb])))); row += ' %+6.1f' % r[nn]
                else: row += '      -'
            T1[(a, b)] = (d, how, r); out(row)
    out('\n   THE SAME LINES AGAINST DELAMBRE\'S (plane distances from his Table V), his Jonquieres as his SIGNAL and as the MILL put back by his rule')
    D = {}
    for how in ('signal', 'mill'):
        out('   Delambre\'s Jonquieres as the %s' % how)
        for (a, b) in T1:
            pa, pb = dpos(a, how), dpos(b, how)
            if pa is None or pb is None: continue
            if how == 'mill' and 'jonquieres' not in (a, b): continue
            d = float(np.hypot(*(pa - pb))); la, lb = MARK[a][0], MARK[b][0]; row = '   %-14s %-14s %10.2f  ' % (a, b, d); r = {}
            pk = frozenset((la, lb))
            if pk in PR: r['print'] = parts(d, PR[pk][-1][1]); row += ' %+6.1f' % r['print']
            else: row += '      -'
            for nn in ('Q', 'H', 'ALL'):
                if la in NETS[nn] and lb in NETS[nn]: r[nn] = parts(d, float(np.hypot(*(NETS[nn][la] - NETS[nn][lb])))); row += ' %+6.1f' % r[nn]
                else: row += '      -'
            D[(a, b, how)] = (d, r); out(row)
    out('\n4. ITEM 2. THE TWO YARDSTICKS AGAINST EACH OTHER (1740 less Delambre: toises, and parts in 10,000 of the line)')
    both = []
    for (a, b), (d, how, r) in T1.items():
        for hw in ('signal', 'mill'):
            if (a, b, hw) not in D: continue
            dl = D[(a, b, hw)][0]; tag = ''
            if 'jonquieres' in (a, b): tag = ' [Delambre\'s end at the %s]' % hw
            elif hw == 'mill': continue
            sound = set((a, b)) in ({'clermont', 'sourdon'}, {'sourdon', 'amiens'})
            if sound: both.append((d - dl) / dl * 1e4)
            out('   %-14s %-14s %10.2f %10.2f  %+6.2f  %+5.1f%s%s' % (a, b, d, dl, d - dl, (d - dl) / dl * 1e4, tag, '   (the same marks in both, by the surveyors\' words)' if sound else ''))
    out('   Brie-Montlhery (not on the typed pages; the book of 1744, p. 38, read before: 13,108.32; Delambre to the tower\'s middle 13,107.2): %+.2f toises, %+.1f parts' % (13108.32 - 13107.2, (13108.32 / 13107.2 - 1) * 1e4)); both.append((13108.32 / 13107.2 - 1) * 1e4)
    out('   the lines between the same marks in both: %s; their middle %+.1f parts in 10,000 (1740 longer)' % (', '.join('%+.1f' % x for x in both), float(np.median(both))))
    # ---------- the forecast line
    dIN, howIN = d1740('clermont', 'sourdon'); dl = float(np.hypot(*(en('clermont') - en('sourdon'))))
    out('\n5. THE FORECAST LINE T1: the survey of 1740\'s Clermont-Sourdon %.2f (%s) less Delambre\'s %.1f = %+.2f toises (asked: longer by 0 to 6): %s' % (dIN, howIN, dl, dIN - dl, 'HOLDS' if 0 <= dIN - dl <= 6 else 'FAILS'))
    # two printed sides and the angle between, if the triangle Clermont-Noyers-Sourdon is not printed as one
    kc, kn = frozenset(('clermont', 'noyers')), frozenset(('noyers', 'sourdon'))
    if kc in printed and kn in printed and 'noyers' in P:
        u = P['clermont'] - P['noyers']; w = P['sourdon'] - P['noyers']; g = math.atan2(abs(u[0] * w[1] - u[1] * w[0]), u[0] * w[0] + u[1] * w[1])
        for (v1, pg1, _, _) in printed[kc]:
            for (v2, pg2, _, _) in printed[kn]:
                out('      by two printed sides (%.2f %s, %.2f %s) and the angle at Noyers from their network (%.4f degrees): %.2f' % (v1, pg1, v2, pg2, math.degrees(g), math.sqrt(v1 * v1 + v2 * v2 - 2 * v1 * v2 * math.cos(g))))
    out('\n6. ITEM 3. THE SHAPE: Clermont, the mill, Coivrel, Sourdon of 1740 (their network) laid on Delambre\'s and on Picard\'s with the size free')
    F4 = ['clermont', 'jonquieres', 'coivrel', 'sourdon']
    def fit(src, tgt, label):
        for leave in [None] + F4:
            ks = [k for k in F4 if k != leave]
            sc, turn, lf, al, pc, mc = picard.helmert([(src[k], tuple(tgt[k])) for k in ks])
            rms = float(np.sqrt(np.mean(np.abs(lf) ** 2))); extra = ''
            if leave:
                z = complex(*tgt[leave]) - (mc + al * (complex(*src[leave]) - pc))      # the target's point less the source's, in the target's frame
                extra = '; the one left out: the second\'s point lies %.1f toises from the first\'s, toward %.0f degrees' % (abs(z), math.degrees(math.atan2(z.real, z.imag)) % 360)
            out('   %-58s %-22s fit %.1f toises (largest %.1f), size %.6f%s' % (label, (leave or 'none') + ' left out:', rms, float(np.max(np.abs(lf))), sc, extra))
    for hw in ('signal', 'mill'):
        fit({k: P[k] for k in F4}, {k: dpos(k, hw) for k in F4}, '1740 on Delambre (his Jonquieres as the %s)' % hw)
    for nn in ('Q', 'H'):
        fit({k: NETS[nn][MARK[k][0]] for k in F4}, {k: P[k] for k in F4}, 'Picard (network %s) on 1740' % nn)
    fit({k: NETS['Q'][MARK[k][0]] for k in F4}, {k: dpos(k, 'mill') for k in F4}, 'Picard (network Q) on Delambre (the mill)')
    out('\n7. ITEM 4. PICARD\'S OBSERVED ANGLES among these marks beside the survey of 1740\'s network and Delambre\'s table (the mill put back): Picard less each, seconds')
    L2 = {v[0]: k for k, v in MARK.items()}
    def angle(Pm, v, a, b):
        u = Pm[a] - Pm[v]; w = Pm[b] - Pm[v]; return math.degrees(math.atan2(abs(u[0] * w[1] - u[1] * w[0]), u[0] * w[0] + u[1] * w[1]))
    DP = {k: dpos(k, 'mill') for k in MARK if MARK[k][1]}
    for o in allobs:
        if all(x in L2 and L2[x] in P for x in (o['v'], o['a'], o['b'])):
            v, a, b = L2[o['v']], L2[o['a']], L2[o['b']]
            t1 = angle(P, v, a, b); row = '   %s%s%s  %-12s between %-12s and %-12s Picard %9.4f   less 1740 %+7.1f"' % (o['a'], o['v'], o['b'], v, a, b, o['deg'], (o['deg'] - t1) * 3600)
            if all(k in DP for k in (v, a, b)): row += '   less Delambre %+7.1f"' % ((o['deg'] - angle(DP, v, a, b)) * 3600)
            out(row + '   ' + o['tag'][:30])
    out('\n8. ITEM 5. THE FIVE NORTHERN LINES BY EACH YARDSTICK (parts in 10,000), and the step from the triangle to the line Coivrel-Sourdon')
    for lab, get in (('the survey of 1740', lambda a, b: T1[(a, b)][2] if (a, b) in T1 else T1[(b, a)][2]),
                     ('Delambre, the mill put back', lambda a, b: D[(a, b, 'mill')][1] if (a, b, 'mill') in D else (D[(b, a, 'mill')][1] if (b, a, 'mill') in D else (D[(a, b, 'signal')][1] if (a, b, 'signal') in D else D[(b, a, 'signal')][1])))):
        for nn, rl in (('Q', 'the route he chose'), ('H', 'the route he rejected'), ('ALL', 'all his angles')):
            v = [get(a, b)[nn] for a, b in NORTH5]
            out('   %-28s %-22s I-K %+5.1f  K-L %+5.1f  I-L %+5.1f  L-N %+5.1f  I-N %+5.1f   middle %+5.1f (from %+5.1f to %+5.1f)   L-N less the triangle\'s mean: %+5.1f' % ((lab, rl) + tuple(v) + (float(np.median(v)), min(v), max(v), v[3] - float(np.mean(v[:3])))))
    os.makedirs(H + 'out', exist_ok=True); open(H + 'out/run.out', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
