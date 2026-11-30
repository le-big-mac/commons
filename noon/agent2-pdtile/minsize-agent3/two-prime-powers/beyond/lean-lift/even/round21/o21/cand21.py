"""Role O21.  Candidates outside the setting M built by hand from the brief's multiset on Z_4849845: two elements of
K = B less (S_3, S_5, S_7) are put into the class of a single element w of 7, which gives the classes (13,3,1^5)
modulo 7 with S_3 and S_5 inside the class of thirteen.  Exact counts (lib19) with the count by the least divisor."""
import sys, itertools, time
import lib19, setm19
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
L = 4849845; t0 = time.time()
S3, S5, S7 = (setm19.single_structure(PIC, L, p) for p in (3, 5, 7))
K = [t for t in range(21) if t not in S3 | S5 | S7]; print('S_3, S_5, S_7 (positions):', sorted(S3), sorted(S5), sorted(S7), ' K:', K)
def setres(B, n, i, q, r):
    m2 = n // q; B[i] = lib19.crt([r % q, B[i] % m2], [q, m2])
best = (0, None); res = []
ws = sorted(S7); pairs = list(itertools.combinations(K, 2))
for w in ws[:int(sys.argv[1])]:
    for a, b in pairs:
        B = PIC[:]; setres(B, L, a, 7, B[w] % 7); setres(B, L, b, 7, B[w] % 7)
        assert not all(setm19.single_structure(B, L, p) is not None for p in (3, 5, 7))
        c = lib19.count(B, L); res.append((c, w, a, b))
        if c > best[0]: best = (c, B[:]); print('%d s: w = %d, pair (%d, %d): %d' % (time.time() - t0, w, a, b, c), flush=True)
res.sort(reverse=True); print('counts met (count, w, a, b), the ten largest:', res[:10]); print('number of candidates counted:', len(res), ' different counts:', sorted(set(r[0] for r in res), reverse=True)[:12])
tot, byd = lib19.count(best[1], L, detail=True)
print('the best candidate: %d bad signings on Z_%d: %s' % (tot, L, sorted(best[1]))); print('  by least divisor:', byd)
print('  classes:', '; '.join('%d: %s' % (p, str(lib19.sizes(best[1], p)).replace(' ', '')) for p in (3, 5, 7, 11, 13, 17, 19)))
