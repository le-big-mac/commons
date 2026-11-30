# named3.py -- the multiset with 218824 (first split (8,6,6), classes (12,2,2,2,2) modulo 5), and the brief's, by second.row
import time
import second as sc
t0 = time.time()
for B, n in (([1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877], 14175),
             ([779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736], 2835)):
    r = sc.row(B, n)
    FAIL = []
    case = sc.check(r, FAIL)
    print(B, "on Z_%d" % n)
    for k, v in r.items():
        print("   ", k, v)
    print("    case:", case, " failures of clauses:", FAIL)
    print("    residues modulo 3, 5, 7:", sorted(b % 3 for b in B), sorted(b % 5 for b in B), sorted(b % 7 for b in B), " modulo 25:", sorted(b % 25 for b in B))
print("seconds %.1f" % (time.time() - t0))
