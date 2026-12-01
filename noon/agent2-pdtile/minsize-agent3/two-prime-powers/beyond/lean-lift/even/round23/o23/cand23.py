"""Role O23.  Candidates outside the setting M built by hand from the brief's multiset on Z_111546435: two elements of
K = B less (S_3, S_5, S_7) are put into the class of a single element w of 7, which gives the classes (15,3,1^5)
modulo 7 with S_3 and S_5 inside the class of fifteen (O21's cand21.py for twenty-three).  Exact counts (lib19) with
the count by the least divisor.  usage: cand23.py SEED SECONDS  (pairs drawn at random until the time is over)"""
import sys, itertools, time, random
import lib19, setm19
PIC = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
L = 111546435; t0 = time.time(); rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2])
S3, S5, S7 = (setm19.single_structure(PIC, L, p) for p in (3, 5, 7))
K = [t for t in range(23) if t not in S3 | S5 | S7]; print('S_3, S_5, S_7 (positions):', sorted(S3), sorted(S5), sorted(S7), ' K:', K, flush=True)
def setres(B, n, i, q, r):
    m2 = n // q; B[i] = lib19.crt([r % q, B[i] % m2], [q, m2])
best = (0, None); res = []
cands = [(w, a, b) for w in sorted(S7) for a, b in itertools.combinations(K, 2)]; rng.shuffle(cands)
for w, a, b in cands:
    if time.time() - t0 > SECS: break
    B = PIC[:]; setres(B, L, a, 7, B[w] % 7); setres(B, L, b, 7, B[w] % 7)
    assert not all(setm19.single_structure(B, L, p) is not None for p in (3, 5, 7))
    c = lib19.count(B, L); res.append((c, w, a, b))
    if c > best[0]: best = (c, B[:]); print('%d s: w = %d, pair (%d, %d): %d' % (time.time() - t0, w, a, b, c), flush=True)
res.sort(reverse=True); print('counts met (count, w, a, b):', res); print('number of candidates counted:', len(res), 'of', len(cands), ' different counts:', sorted(set(r[0] for r in res), reverse=True))
tot, byd = lib19.count(best[1], L, detail=True)
print('the best candidate: %d bad signings on Z_%d: %s' % (tot, L, sorted(best[1]))); print('  by least divisor:', byd)
print('  classes:', '; '.join('%d: %s' % (p, str(lib19.sizes(best[1], p)).replace(' ', '')) for p in (3, 5, 7, 11, 13, 17, 19, 23)))
