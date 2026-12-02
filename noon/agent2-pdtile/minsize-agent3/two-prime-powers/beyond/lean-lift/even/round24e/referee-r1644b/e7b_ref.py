# Referee's tests of Lemma E7, Lemma S, Theorem R1644 (sum of the placement) and Remark T7 on built multisets (exact counts by cnt_ref.py).
import random, time, sys, itertools
from cnt_ref import analyse
exec(open('tab_ref.py').read().split("print('== as the text")[0])
T0 = time.time(); LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 560.0
fam_sel = sys.argv[1] if len(sys.argv) > 1 else 'all'
rng = random.Random(20261202)
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def assign5(s, y, z):
    t5 = [None]*24
    cl = [t for t in range(5) for _ in range(s[t]-y[t]-z[t])]; rng.shuffle(cl); t5[:16] = cl
    yl = [t for t in range(5) for _ in range(y[t])]; rng.shuffle(yl); t5[16:20] = yl
    zl = [t for t in range(5) for _ in range(z[t])]; rng.shuffle(zl); t5[20:24] = zl
    return t5
def place(parts, cap, prefer=None):
    chosen = []
    for p in parts:
        cands = [g for g in range(len(cap)) if cap[g] >= p and g not in chosen]
        if prefer:
            pc = [g for g in cands if g in prefer]
            if pc: cands = pc
        if not cands: return None
        g = rng.choice(cands); chosen.append(g); cap[g] -= p
    return chosen
def assign7(L, zpat, ypat, alike):
    cap = list(L); rng.shuffle(cap)
    zc = place(zpat, cap)
    if zc is None: return None
    yc = place(ypat, cap, prefer=zc if alike else None)
    if yc is None: return None
    r7 = [None]*24
    zl = [g for g, p in zip(zc, zpat) for _ in range(p)]; rng.shuffle(zl); r7[20:24] = zl
    yl = [g for g, p in zip(yc, ypat) for _ in range(p)]; rng.shuffle(yl); r7[16:20] = yl
    cl = [g for g in range(7) for _ in range(cap[g])]; rng.shuffle(cl)
    if len(cl) != 16: return None
    r7[:16] = cl
    return r7
def build(t5, r7, extra=()):
    # extra: list of (modulus, residues[24]); modulus 3: C 0, Y 1, Z 2
    r3 = [0]*16 + [1]*4 + [2]*4
    mods = [3, 5, 7] + [m for m, _ in extra]
    B = [crt([r3[k], t5[k], r7[k]] + [res[k] for _, res in extra], mods) for k in range(24)]
    n = 1
    for m in mods: n *= m
    return B, n
def build_gen(parts):
    mods = [m for m, _ in parts]
    B = [crt([res[k] for _, res in parts], mods) for k in range(24)]
    n = 1
    for m in mods: n *= m
    return B, n
def Sbound(s, y, z):
    a = tuple(s[t]-z[t] for t in range(5)); a2 = tuple(s[t]-y[t] for t in range(5))
    ey, ez = evp(y, s), evp(z, s)
    if ey and ez:
        e = 512 if (srt(a) in H20 or srt(a2) in H20) else 768
        two = 0 if (srt(a) == (4,4,4,4,4) and srt(a2) == (4,4,4,4,4)) else 2
        return Fval(s, y, z) + e + 6*tt(a) + 6*tt(a2) + two
    c = []
    if not ez: c.append(6*nb(a))
    if not ey: c.append(6*nb(a2))
    return min(c)
N24 = dict(LISTS)
T7R = {(4,4,4,4,4,2,2): (256, 2056), (6,4,4,4,2,2,2): (256, 1928), (6,6,4,2,2,2,2): (480, 1808), (8,4,4,2,2,2,2): (512, 1800)}
stats = {}; fails = []
def check(name, fam, B, n, note=''):
    r = analyse(B, n)
    st = stats.setdefault(fam, {'count': 0, 'maxR_side': 0, 'maxmult14': 0, 'hyp_sides': 0, 'sides_R_pos': 0, 'maxRnot14': 0, 'max_SpN': 0, 'mult4_zlists': set(), 'maxR_by_zlist': {}, 'max_R_plus_AB': 0, 'nohyp_maxmult14': 0, 'nohyp_maxR': 0, 'eq8706': 0, 'maxout': 0, 'E7_asserted_sides': 0, 'S_asserted': 0, 'T7_asserted': 0, 'second_level_sides': 0})
    st['count'] += 1
    def fail(msg): fails.append((name, fam, msg, B, n)); print('FAIL', name, fam, msg, B, n, flush=True)
    if not r['cover_ok']: fail('cover')
    if r['E'] != 382096: fail('E')
    if not (r['A_W_ok'] and r['A2_W_ok']): fail('Lemma W')
    if r['A_E'] > 128 or r['A2_E'] > 128: fail('E20 128')
    st['max_SpN'] = max(st['max_SpN'], r['SpN']); st['maxout'] = max(st['maxout'], r['out'])
    if r['heavy']:
        s, y, z = r['s'], r['y'], r['z']
        a = tuple(s[t]-z[t] for t in range(5)); a2 = tuple(s[t]-y[t] for t in range(5))
        for side, vec, lst in (('A', z, a), ('A2', y, a2)):
            hyp = evp(vec, s) and srt(lst) in H20
            R = r[side+'_R']; mm = r[side+'_maxmult14']
            if hyp:
                st['hyp_sides'] += 1; st['E7_asserted_sides'] += 1
                if R > 0: st['sides_R_pos'] += 1
                st['maxR_side'] = max(st['maxR_side'], R); st['maxmult14'] = max(st['maxmult14'], mm)
                st['maxRnot14'] = max(st['maxRnot14'], r[side+'_Rnot14'])
                zl = r.get(side+'_zlist7'); 
                if r.get(side+'_l7') and r.get(side+'_l7') > 1: st['second_level_sides'] += 1
                key = str(zl); st['maxR_by_zlist'][key] = max(st['maxR_by_zlist'].get(key, 0), r[side+'_R14'])
                if R > 512: fail('E7: more than 512 on side %s: %d' % (side, R))
                if mm > 4: fail('E7: multiplicity %d on side %s' % (mm, side))
                if mm == 4:
                    st['mult4_zlists'].add(key)
                    if zl is not None and zl != (4,): fail('E7: 4 for one eta but Z-list %s on side %s' % (zl, side))
                if r[side+'_Rnot14'] > 156: fail('E7: kinds 11/13 more than 156')
                if r.get(side+'_R14_e_not_mult', 0) != 0: fail('E7: bad at 3^j0 e with e not a multiple of 7^l')
                if r[side+'_R14'] > 0 and r[side+'_Rnot14'] > 0: fail('E7: kind 7 beside kinds 11/13 on side %s' % side)
                if r[side+'_other'] != 0 and tt(lst) == 0: fail('Lemma H(2): eta outside Pure and E for a list of H20')
            else:
                st['nohyp_maxmult14'] = max(st['nohyp_maxmult14'], mm); st['nohyp_maxR'] = max(st['nohyp_maxR'], R)
        bS = Sbound(s, y, z); st['S_asserted'] += 1
        if r['SpN'] > bS: fail('Lemma S: %d > %d' % (r['SpN'], bS))
        if r['SpN'] == 8706: st['eq8706'] += 1
        if evp(y, s) and evp(z, s) and r['pure_both'] > Fval(s, y, z): fail('Lemma F')
        c = tuple(s[t]-y[t]-z[t] for t in range(5))
        tot = 382096 + IIIcol(c) + bS + N24[s]
        if r['out'] > tot: fail('Theorem: %d > %d' % (r['out'], tot))
        if r['Np'] > N24[s]: fail('N24 number')
        main = (s == (8,4,4,4,4) and y == (4,0,0,0,0) and z == (4,0,0,0,0))
        if main:
            if r['R'] != r['A_R'] or r['R'] != r['A2_R']: fail('main placement: R is not the set with eta in E(A) outside Pure: %d %d %d' % (r['R'], r['A_R'], r['A2_R']))
            if r['pure_both'] != 8194: fail('main: pure both %d' % r['pure_both'])
            if r['pureB'] != 28728: fail('main: pure B')
            st['max_R_plus_AB'] = max(st['max_R_plus_AB'], r['R'] + r['AB'])
            if r['out'] > 382096 + r['IIIo'] + 8194 + 28728 + r['R'] + r['AB']: fail('T7 first sum')
            l7 = r.get('list7')
            if r.get('l7') is not None and l7 in T7R:
                st['T7_asserted'] += 1
                if r['R'] > T7R[l7][0]: fail('T7: R %d > %d for %s' % (r['R'], T7R[l7][0], l7))
                if r['AB'] > T7R[l7][1]: fail('T7: A(B) %d > %d' % (r['AB'], T7R[l7][1]))
                if r['R'] + r['AB'] > 2312: fail('T7: 2312')
            else:
                if r['AB'] > 2016: fail('A24: 2016')
            if r['R'] + r['AB'] > 2312: print('ABOVE 2312', name, r['R'], r['AB'], B, n, flush=True)
    print(name, fam, 'n=%d' % n, 's,y,z=', r['s'], r['y'], r['z'], 'l7', r.get('l7'), r.get('list7'), 'SpN', r['SpN'], 'pure_both', r['pure_both'], 'R', r['R'], 'AB', r['AB'], 'Np', r['Np'], 'out', r['out'],
          '| A: R', r['A_R'], 'R14', r['A_R14'], 'mult', r['A_maxmult14'], 'zl', r.get('A_zlist7'), 'lA', r.get('A_l7'), 'Es', r['A_Esums'], 'oth', r['A_other'],
          '| A2: R', r['A2_R'], 'R14', r['A2_R14'], 'mult', r['A2_maxmult14'], 'zl', r.get('A2_zlist7'), 'lA', r.get('A2_l7'), 'Es', r['A2_Esums'], 'oth', r['A2_other'], note, flush=True)
    return r
def left(): return LIMIT - (time.time() - T0)
L7 = [(8,4,4,2,2,2,2), (4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2), (6,6,6,2,2,2,0), (8,8,2,2,2,2,0), (5,5,4,4,2,2,2), (7,5,4,2,2,2,2), (8,8,8,0,0,0,0), (6,6,6,6,0,0,0)]
PATS = [(4,), (2,2), (3,1), (2,1,1), (1,1,1,1)]
MAIN = ((8,4,4,4,4), (4,0,0,0,0), (4,0,0,0,0))
H20PL = [((8,4,4,4,4), (2,0,0,0,2), (4,0,0,0,0)), ((8,6,4,4,2), (4,0,0,0,0), (4,0,0,0,0)), ((6,6,4,4,4), (0,4,0,0,0), (2,2,0,0,0)),
         ((10,4,4,4,2), (4,0,0,0,0), (4,0,0,0,0)), ((12,4,4,2,2), (4,0,0,0,0), (4,0,0,0,0)), ((10,8,2,2,2), (4,0,0,0,0), (0,4,0,0,0)),
         ((8,8,4,2,2), (0,4,0,0,0), (0,4,0,0,0)), ((8,6,6,2,2), (4,0,0,0,0), (4,0,0,0,0)), ((6,6,6,4,2), (0,0,4,0,0), (0,2,2,0,0)),
         ((8,4,4,4,4), (2,2,0,0,0), (2,2,0,0,0)), ((6,6,4,4,4), (2,2,0,0,0), (2,2,0,0,0)), ((10,6,4,2,2), (4,0,0,0,0), (2,2,0,0,0))]
k = 0
if fam_sel in ('all', 'F1'):
    # F1: main placement, every list of 7, every pattern of Z and of Y (alike and not)
    for L in L7:
        for zp in PATS:
            for yp, alike in ((zp, True), (rng.choice(PATS), False), ((4,), True)):
                if left() < 0.45*LIMIT: break
                r7 = assign7(L, zp, yp, alike)
                if r7 is None: continue
                B, n = build(assign5(*MAIN), r7); k += 1
                check('F1-%d' % k, 'F1 main placement, Z_105', B, n, 'L7=%s zp=%s yp=%s alike=%s' % (L, zp, yp, alike))
if fam_sel in ('all', 'F2'):
    # F2: other placements with a union of H20
    for rep in range(3):
        for pl in H20PL:
            if left() < 0.30*LIMIT: break
            L = rng.choice(L7[:9]); zp = rng.choice(PATS[:2]) if rep < 2 else rng.choice(PATS); yp = zp if rng.random() < 0.7 else rng.choice(PATS)
            r7 = assign7(L, zp, yp, True)
            if r7 is None: continue
            B, n = build(assign5(*pl), r7); k += 1
            check('F2-%d' % k, 'F2 other placements with a union of H20, Z_105', B, n, 'L7=%s zp=%s yp=%s' % (L, zp, yp))
if fam_sel in ('all', 'F3'):
    # F3: a second level of 7 (modulus 3*5*49)
    modes = ['split', 'Aone-same', 'Aone-other']
    for rep in range(60):
        if left() < 0.12*LIMIT: break
        mode = modes[rep % 3]
        pl = MAIN if rep % 2 == 0 else rng.choice(H20PL)
        t5 = assign5(*pl)
        if mode == 'split':
            L = rng.choice(L7[:5]); zp = rng.choice(PATS[:2]); r7 = assign7(L, zp, zp, True)
            if r7 is None: continue
            g = r7[20]; idx = [i for i in range(24) if r7[i] == g]
            sub = rng.choice(['21^6', '1^7+1', 'pairs', 'random', 'YZalike'])
            u = [0]*24
            if sub == '21^6' and len(idx) >= 8:
                rng.shuffle(idx); 
                for j, i in enumerate(idx): u[i] = min(j, 6) if j < 7 else rng.randrange(7)
            elif sub == '1^7+1':
                rng.shuffle(idx)
                for j, i in enumerate(idx): u[i] = j % 7
            elif sub == 'pairs':
                for j, i in enumerate(idx): u[i] = (j // 2) % 7
            elif sub == 'YZalike':
                for j in range(4): u[16+j] = j % 7; u[20+j] = j % 7
                for i in idx:
                    if i < 16: u[i] = rng.randrange(7)
            else:
                for i in idx: u[i] = rng.randrange(7)
            r49 = [r7[i] + 7*u[i] for i in range(24)]
        else:
            LA = rng.choice([(4,4,4,2,2,2,2), (6,4,2,2,2,2,2), (8,2,2,2,2,2,2)])
            cap = list(LA); rng.shuffle(cap)
            yp = rng.choice(PATS[:2]); yc = place(yp, cap)
            if yc is None: continue
            u = [0]*24
            yl = [g for g, p in zip(yc, yp) for _ in range(p)]; u[16:20] = yl
            cl = [g for g in range(7) for _ in range(cap[g])]; rng.shuffle(cl); u[:16] = cl
            if mode == 'Aone-same':
                # Z in the same class modulo 7, at the second level like Y, or in one class, or spread
                how = rng.choice(['likeY', 'one', 'spread'])
                if how == 'likeY': u[20:24] = yl
                elif how == 'one': u[20:24] = [rng.randrange(7)]*4
                else: u[20:24] = [rng.randrange(7) for _ in range(4)]
                r49 = [7*u[i] for i in range(24)]
            else:
                u[20:24] = yl if rng.random() < 0.5 else [rng.randrange(7) for _ in range(4)]
                zr = rng.choice([[1]*4, [1,1,2,2], [1,2,3,4]])
                r49 = [7*u[i] for i in range(20)] + [zr[j] + 7*u[20+j] for j in range(4)]
        r3 = [0]*16 + [1]*4 + [2]*4
        B, n = build_gen([(3, r3), (5, t5), (49, r49)]); k += 1
        check('F3-%d' % k, 'F3 second level of 7, Z_735', B, n, 'mode=%s pl=%s' % (mode, pl))
if fam_sel in ('all', 'F4'):
    # F4: the kinds 11 and 13 (moduli 1155 and 1365), and (4,2^10) at 11 beside the best structure of 7
    r3 = [0]*16 + [1]*4 + [2]*4
    for rep in range(40):
        if left() < 0.03*LIMIT: break
        pl = MAIN if rep % 2 == 0 else rng.choice(H20PL)
        t5 = assign5(*pl)
        kind = ['k11', 'k13', 'm3like', 'k11b'][rep % 4]
        if kind in ('k11', 'k11b'):
            # A: T of ten (r11 = 0; four with r7 = 0, six with r7 = 1..6), ten single classes of 11 (r7 = 0)
            rolesA = [('T', 0, 0)]*4 + [('T', g, 0) for g in range(1, 7)] + [('S', 0, c) for c in range(1, 11)]
            perm = list(range(20))
            if kind == 'k11': ysel = [0, 1, 2, 3] if rep % 8 < 4 else rng.sample(range(20), 4)
            else: ysel = rng.sample(range(4, 20), 4)
            rest = [i for i in range(20) if i not in ysel]; rng.shuffle(rest)
            order = rest + ysel            # C first (16), then Y (4)
            r7 = [rolesA[i][1] for i in order]; r11 = [rolesA[i][2] for i in order]
            zmode = rng.choice(['copy', 'copy', 'const'])
            if zmode == 'copy': r7 += r7[16:20]; r11 += r11[16:20]
            else: r7 += [r7[16]]*4; r11 += [r11[16]]*4
            B, n = build_gen([(3, r3), (5, t5), (7, r7), (11, r11)])
        elif kind == 'k13':
            rolesA = [('T', 0, 0)]*2 + [('T', g, 0) for g in range(1, 7)] + [('S', 0, c) for c in range(1, 13)]
            ysel = rng.sample(range(20), 4)
            rest = [i for i in range(20) if i not in ysel]; rng.shuffle(rest)
            order = rest + ysel
            r7 = [rolesA[i][1] for i in order]; r13 = [rolesA[i][2] for i in order]
            r7 += r7[16:20]; r13 += r13[16:20]
            B, n = build_gen([(3, r3), (5, t5), (7, r7), (13, r13)])
        else:
            L = rng.choice(L7[:4]); r7 = assign7(L, (4,), (4,), True)
            if r7 is None: continue
            # eleven: (4,2^10) for B, laid at random or with Y, Z in classes of their own
            cl11 = [0]*4 + [g for g in range(1, 11) for _ in (0, 1)]; rng.shuffle(cl11)
            B, n = build_gen([(3, r3), (5, t5), (7, r7), (11, cl11)])
        k += 1
        check('F4-%d' % k, 'F4 kinds 11 and 13', B, n, 'kind=%s pl=%s' % (kind, pl))
if fam_sel in ('all', 'F5'):
    # F5: the hypothesis of Lemma E7 fails (no union of H20, or a union that is not heavy): what the multiplicity is there
    NOH = [((12,6,2,2,2), (2,2,0,0,0), (2,2,0,0,0)), ((14,4,2,2,2), (4,0,0,0,0), (4,0,0,0,0)), ((16,2,2,2,2), (4,0,0,0,0), (4,0,0,0,0)),
           ((8,4,4,4,4), (1,1,1,1,0), (1,1,1,1,0)), ((8,4,4,4,4), (3,1,0,0,0), (3,1,0,0,0)), ((6,6,4,4,4), (1,1,2,0,0), (1,1,2,0,0)), ((12,6,2,2,2), (0,4,0,0,0), (1,1,0,0,2))]
    for rep in range(28):
        if left() < 5: break
        pl = NOH[rep % len(NOH)]
        L = rng.choice(L7[:5]); zp = rng.choice(PATS[:2]); r7 = assign7(L, zp, zp, True)
        if r7 is None: continue
        B, n = build(assign5(*pl), r7); k += 1
        check('F5-%d' % k, 'F5 hypothesis of E7 fails', B, n, 'pl=%s' % (pl,))
if fam_sel in ('more', 'F6'):
    # F6: the hypothesis of Lemma E7 on ONE side (z even and proper, a in H20), the other union not heavy
    ONE = [((8,4,4,4,4), (1,1,1,1,0), (4,0,0,0,0)), ((8,4,4,4,4), (3,1,0,0,0), (4,0,0,0,0)), ((8,4,4,4,4), (4,0,0,0,0), (1,1,1,1,0)),
           ((6,6,4,4,4), (1,1,2,0,0), (2,2,0,0,0)), ((10,4,4,4,2), (1,1,1,1,0), (4,0,0,0,0)), ((8,6,4,4,2), (1,1,2,0,0), (4,0,0,0,0)),
           ((12,4,4,2,2), (1,1,2,0,0), (4,0,0,0,0)), ((8,4,4,4,4), (2,1,1,0,0), (2,2,0,0,0))]
    for rep in range(5):
        for pl in ONE:
            if left() < 0.88*LIMIT: break
            L = rng.choice(L7[:5]); zp = (4,) if rep < 3 else rng.choice(PATS[:2])
            r7 = assign7(L, zp, zp, True)
            if r7 is None: continue
            B, n = build(assign5(*pl), r7); k += 1
            check('F6-%d' % k, 'F6 hypothesis of E7 on one side only, Z_105', B, n, 'L7=%s zp=%s pl=%s' % (L, zp, pl))
if fam_sel in ('more', 'F7'):
    # F7: main placement; the seven lists of 7 with Y and Z laid for many signings of R; (4,2^10) at 11 at random (Z_1155)
    r3 = [0]*16 + [1]*4 + [2]*4
    for rep in range(70):
        if left() < 0.70*LIMIT: break
        L = L7[rep % 7]
        zp = (4,) if rep % 3 != 2 else (2,2)
        r7 = assign7(L, zp, zp, True)
        if r7 is None: continue
        if rep % 2 == 0:
            cl11 = [0]*4 + [g for g in range(1, 11) for _ in (0, 1)]; rng.shuffle(cl11)
        else:
            # the four elements of the class of four of 11 are Z or Y, the pairs at random
            pr = [g for g in range(1, 11) for _ in (0, 1)]; rng.shuffle(pr)
            cl11 = pr[:16] + (pr[16:20] + [0]*4 if rep % 4 == 1 else [0]*4 + pr[16:20])
        B, n = build_gen([(3, r3), (5, assign5(*MAIN)), (7, r7), (11, cl11)]); k += 1
        check('F7-%d' % k, 'F7 main placement, seven lists of 7, (4,2^10) at 11, Z_1155', B, n, 'L7=%s zp=%s' % (L, zp))
if fam_sel in ('more', 'F9'):
    # F9: main placement; for each of the seven lists of 7 every way (up to the order of equal classes) to lay Y and Z on the seven classes
    # for which my count W of t7_ref.py is positive: the exact |R| against W
    exec(open('t7_ref.py').read().split("comps = [c for c in itertools.product(range(5), repeat=7)")[0])
    comps7 = [c for c in itertools.product(range(5), repeat=7) if sum(c) == 4]
    LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
    seen = set(); pats = []
    for L in LISTS7:
        for z7 in comps7:
            for y7 in comps7:
                if any(y7[g] + z7[g] > L[g] for g in range(7)): continue
                w = W(L, y7, z7)
                if not w: continue
                key = (L, tuple(sorted(zip(L, y7, z7))))
                if key in seen: continue
                seen.add(key); pats.append((L, y7, z7, w))
    print('F9: patterns with W > 0:', len(pats), flush=True)
    eqs = 0; done = 0; f9max = {}
    for L, y7, z7, w in pats:
        if left() < 0.15*LIMIT: break
        r7 = [None]*24
        cl = [g for g in range(7) for _ in range(L[g]-y7[g]-z7[g])]; rng.shuffle(cl); r7[:16] = cl
        r7[16:20] = [g for g in range(7) for _ in range(y7[g])]; r7[20:24] = [g for g in range(7) for _ in range(z7[g])]
        B, n = build(assign5(*MAIN), r7); k += 1; done += 1
        r = check('F9-%d' % k, 'F9 main placement, every laying with W > 0, Z_105', B, n, 'L7=%s y7=%s z7=%s W=%d' % (L, y7, z7, w))
        if r['R'] > w: fails.append(('F9', 'R above W', B, n)); print('FAIL F9: R %d above W %d' % (r['R'], w), B, n, flush=True)
        if r['R'] == w: eqs += 1
        f9max[L] = max(f9max.get(L, 0), r['R'])
    print('F9: %d of %d patterns counted; |R| = W in %d; largest |R| by list: %s' % (done, len(pats), eqs, f9max), flush=True)
if fam_sel in ('more', 'F8'):
    # F8: every list, random placements among all (most have a union that is not heavy), random lists of 7
    for rep in range(200):
        if left() < 5: break
        s = LISTS[rep % 13][0]
        while True:
            y = rng.choice(comps); z = rng.choice(comps)
            if all(y[t] + z[t] <= s[t] for t in range(5)): break
        L = rng.choice(L7[:9]); zp = rng.choice(PATS[:2]); r7 = assign7(L, zp, zp, True)
        if r7 is None: continue
        B, n = build(assign5(s, y, z), r7); k += 1
        check('F8-%d' % k, 'F8 every list, random placements, Z_105', B, n, 'L7=%s' % (L,))
print('SUMMARY')
for fam, st in stats.items(): print(fam, {a: (sorted(b) if isinstance(b, set) else b) for a, b in st.items()})
print('multisets counted:', k, ' failures:', len(fails), ' seconds: %.0f' % (time.time()-T0))
