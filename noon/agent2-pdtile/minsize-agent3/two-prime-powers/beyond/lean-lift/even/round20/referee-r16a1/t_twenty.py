# Twenty elements: the sentence "one divisor divides all the others" and the like of Lemma U18 (I) both fail (a remark of the referee's).
# On Z_455: residues (mod 7, mod 13): (0, b) for b = 0..12 and (a, 0) for a = 0..6 (the residue (0,0) twice); modulo 5 four elements in each class.
import rc, chk
rows = [[0, b] for b in range(13)] + [[a, 0] for a in range(7)]
B = [rc.crt([t % 5, r[0], r[1]], [5, 7, 13]) for t, r in enumerate(rows)]; n = 455
print("B =", B, "on Z_455; classes modulo 5:", [sum(1 for b in B if b % 5 == c) for c in range(5)], "; modulo 7:", sorted([sum(1 for b in B if b % 7 == c) for c in range(7)], reverse=True),
      "; modulo 13:", sorted([sum(1 for b in B if b % 13 == c) for c in range(13)], reverse=True))
ds, M, S = rc.masks(B, n)
print("the signing with twenty equal signs is bad exactly at", [d for j, d in enumerate(ds) if (int(M[0]) >> j) & 1])
st = chk.new20(); print("check20 (E, kind 7, kind 11, kind 13, N'):", chk.check20(B, n, st))
