# Referee n1b: Lemma N1 (ii) with the inequality in the right direction (my line in rn1r.py had it reversed)
import rn1lib as L
c = L.cfrac
ok = all(c(M + 2 - tt) * c(M) <= c(M - tt) * c(M + 2) for tt in range(0, 200, 2) for M in range(tt + 2, 400, 2))
n = sum(1 for tt in range(0, 200, 2) for M in range(tt + 2, 400, 2))
print("Lemma N1 (ii): c_(M+2-t)/c_(M+2) <= c_(M-t)/c_M for even t < 200 and even t < M < 400 (%d pairs): %s" % (n, ok))
