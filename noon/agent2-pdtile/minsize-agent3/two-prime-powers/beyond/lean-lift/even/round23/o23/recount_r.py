"""Role O23, after the referee's report.  The referee's three multisets counted exactly by lib19 (T19's counter by
slices): (1) twenty-three elements on Z_37182145 = Z_(5*7*11*13*17*19*23) (the report: 237842, by the least divisor);
(2) twenty-three elements on Z_35, heavy at 7 and not at 5 (the report: |N_7(B)| = 49132); (3) twenty-two elements
on Z_35 with the classes (4,3^6) modulo 7 (the report: 1458 signings bad at 35 outside sum 0)."""
import numpy as np
import lib19, setm19
B1 = [5717712, 6770764, 7599865, 8530555, 11623325, 11783835, 11809270, 12422060, 12713750, 14254075, 17272255, 17287725, 23098075, 23874851, 24863223, 26151125, 26780705, 27064290, 30719360, 33067125, 34744255, 35429680, 35540780]
n1 = 37182145; assert len(B1) == 23 and n1 == 5 * 7 * 11 * 13 * 17 * 19 * 23
tot, byd = lib19.count(B1, n1, detail=True)
print('(1) the referee\'s multiset on Z_%d (prime to 3): %d bad signings; by least divisor: %s' % (n1, tot, byd))
print('    classes:', '; '.join('%d: %s' % (p, str(lib19.sizes(B1, p)).replace(' ', '')) for p in (5, 7, 11, 13, 17, 19, 23)), flush=True)
B2 = [4, 4, 4, 9, 11, 11, 11, 11, 14, 18, 18, 19, 24, 25, 25, 25, 25, 29, 32, 32, 32, 32, 34]; assert len(B2) == 23
A = lib19.signs(23); bad = np.zeros(A.shape[0], bool); by = {}
for d in (5, 7, 35):
    ix = lib19.bad_at(B2, d, A); by[d] = 2 * int(ix.size)
    if d != 5: bad[ix] = True
h5 = setm19.single_structure(B2, 35, 5) is not None; h7 = setm19.single_structure(B2, 35, 7) is not None
print('(2) the referee\'s multiset on Z_35: classes modulo 5: %s, modulo 7: %s; heavy at 5: %s, heavy at 7: %s; bad at 5: %d, at 7: %d, at 35: %d; |N_7(B)| (bad at 7 or at 35) = %d; bad signings in all: %d' % (lib19.sizes(B2, 5), lib19.sizes(B2, 7), h5, h7, by[5], by[7], by[35], 2 * int(bad.sum()), lib19.count(B2, 35)), flush=True)
D = [28, 14, 0, 21, 22, 22, 22, 2, 2, 2, 17, 17, 17, 32, 32, 32, 12, 12, 12, 27, 27, 27]; assert len(D) == 22
A = lib19.signs(22); F0 = A.sum(axis=1) == 0; out = {}
for d in (5, 7, 35):
    ix = lib19.bad_at(D, d, A); v = np.zeros(A.shape[0], bool); v[ix] = True; out[d] = (2 * int(v.sum()), 2 * int((v & ~F0).sum()))
print('(3) the referee\'s twenty-two elements on Z_35: classes modulo 7: %s, modulo 5: %s; (bad, bad outside sum 0) at 5: %s, at 7: %s, at 35: %s' % (lib19.sizes(D, 7), lib19.sizes(D, 5), out[5], out[7], out[35]))
