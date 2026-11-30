# Referee of R16b, second look: the statements added after the report, asserted on multisets of twenty elements of the
# row with my own counter (pc.pieces).  usage: second.py MODE SEED SECONDS   MODE: g5 | g5b | ex2 (fam.py's families) | bx
# bx: A = C u P is R16a's A_X (two of its elements, chosen at random, are P), P' congruent to P modulo m1 and to P
# swapped modulo m2, m1*m2 = 5005 (signings without a least divisor exist on A).
import sys, random
src = open('fam.py').read().split("best = {}")[0]
mode0 = sys.argv[1]
if mode0 == 'bx': sys.argv[1] = 'g5'
exec(src)                                    # the generators of fam.py (gen_g5, gen_ex, crt, rnd, t0, secs, mode)
from math import gcd
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]

def gen_bx():
    pos = list(range(18)); rnd.shuffle(pos)
    z = rnd.random()
    if z < 0.5: pos = [p for p in range(18) if p not in (0, 12)] + [0, 12]      # P = (V_1, M_3)-like: first and thirteenth
    A = [AX[p] for p in pos]
    primes = [5, 7, 11, 13]
    m1 = [p for p in primes if rnd.random() < 0.5]
    if rnd.random() < 0.4: m1 = [5, 11]                                           # 55 against 91, as in B_X
    p1, p2 = A[16], A[17]
    q = crt([2] + [(p1 if p in m1 else p2) % p for p in primes], [3] + primes)
    q1 = crt([2] + [(p2 if p in m1 else p1) % p for p in primes], [3] + primes)
    B = [crt([0, a % 5005], [3, 5005]) for a in A[:16]] + [crt([1, a % 5005], [3, 5005]) for a in A[16:]] + [q, q1]
    return B, 15015, 'bx'

def live5(M, n):
    return any(pc.live(M, 5, i) for i in range(1, pc.vp(n, 5) + 1))

cnt = {}; nfail = 0; best = {}
def c(k): cnt[k] = cnt.get(k, 0) + 1
def up(k, v):
    if v > best.get(k, -1): best[k] = v
while time.time() - t0 < secs:
    B, n, kind = gen_bx() if mode0 == 'bx' else (gen_g5() if mode0 in ('g5', 'g5b') else gen_ex())
    try:
        info, fails = pc.pieces(B, n)
    except AssertionError:
        continue
    c('multisets')
    j0, cls = pc.split3(B, n)
    order = cls[0] + cls[1] + cls[2]
    Bo = [B[i] for i in order]
    C, P, P1 = Bo[:16], Bo[16:18], Bo[18:]
    S = info['S']
    for nm, Am in (('A', C + P), ('A1', C + P1)):
        dbl = info[nm + '_dbl']; exc_pats = info[nm + '_HUfail_patterns']
        if dbl:
            c('eta with two preimages on ' + nm)
            # Lemma I20: such an eta has no least divisor;  Lemma I6: it is bad at a top-live multiple of 5
            for ds in info.get(nm + '_dbl_divs', []):
                g = 0
                for d in ds: g = gcd(g, d)
                M = [d for d in ds if not any(e != d and d % e == 0 for e in ds)]
                if g in ds: fails.append(nm + '-I20-first')
                if not any(d % 5 == 0 and pc.top_live(Am, d) for d in M): fails.append(nm + '-I6-first')
        if exc_pats:
            c('Exc not empty on ' + nm)
            for ds in exc_pats:
                M = [d for d in ds if not any(e != d and d % e == 0 for e in ds)]
                if not any(d % 5 == 0 and pc.top_live(Am, d) for d in M): fails.append(nm + '-I6-Exc')
                if sum(1 for d in M if d % 5) > 1: fails.append(nm + '-K-chain')
        if info[nm + '_g44442']:
            c('(0+) applies to ' + nm)
            if dbl: fails.append(nm + '-S20+(0+)')
            if S > info[nm + '_NP']: fails.append(nm + '-S20+(0+)-count')
            if info[nm + '_EX'] and S > 520: fails.append(nm + '-S20+(0+)-520')
        if not live5(Am, n):
            c('no live level of 5 for ' + nm)
            if dbl or exc_pats: fails.append(nm + '-I6-inj')
            if S > 32 or info[nm + '_NP'] != info[nm + '_E'] or S > info[nm + '_NP']: fails.append(nm + '-I6-32')
            up('S without a live level of 5 for A or A1 (at most 32)', S)
    if not live5(Bo, n):
        c('no live level of 5 for B')
        up('Bad outside F0 without a live level of 5 for B (at most 31872)', info['BAD'])
        if info['BAD'] > 31872 or info['Y'] or S > 32: fails.append('V5')
    if info['case'] == 'b1':
        up('b1: S (at most 64)', S)
        if S > 64: fails.append('S20b1-64')
    if info['case'] == 'b2':
        up('b2: S (at most 36)', S)
        if S > 36: fails.append('S20+(b2+)-36')
    if info['case'] in ('b1', 'b2'):
        up('44444, C meets all five: Bad outside F0 (at most 34026)', info['BAD'])
        up('44444, C meets all five: S + 4Y (at most 136)', S + 4 * info['Y'])
        if info['BAD'] > 34026 or S + 4 * info['Y'] > 136: fails.append('S20+-34026')
    if info['BAD'] == 34434:
        c('with 34434')
        if not (info['A_EX'] == 0 and info['A1_EX'] == 0 and info['A_E'] == 32 and info['A1_E'] == 32): fails.append("R20'(2+)")
    up('S', S); up('Bad outside F0', info['BAD'])
    if fails:
        nfail += 1
        print('FAIL', fails, kind, n, B, info, flush=True)
    if info['BAD'] > 34434: print('RECORD', info['BAD'], n, B, flush=True)
print('mode', mode0, 'seed', sys.argv[2], 'seconds', round(time.time() - t0), 'with a failed clause', nfail)
for k in sorted(cnt): print('COUNT', k, cnt[k])
for k in sorted(best): print('MAX', k, best[k])
