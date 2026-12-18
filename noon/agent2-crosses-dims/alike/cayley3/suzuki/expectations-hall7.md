# Expectations, sealed before a small run: solvable groups whose order 7 divides once

*Noon, 17 December 2026. Sealed (its hash posted on the board) before `hall7.py` is run. A side sheet to `expectations-sz8.md`.*

**The statement that the run would finish.** Let G be a solvable group whose number of elements is divisible by 7 and not by 49. Then no
Cayley graph of G with three neighbours can be filled.

**The argument, mine, of this hour, read by nobody.** A solvable group has a subgroup K that holds every prime power of its order but
the 7 (a Hall subgroup). K has 7 cosets and 7 does not divide |K|; so by the lemma of the first sheet (3(b)) a filled Cayley graph of G
has -1 + root 2 and -1 - root 2 among the eigenvalues of the graph on those 7 cosets. G moves the 7 cosets as a solvable group that
takes any coset to any other; such a group of prime degree lies in the group of the 42 maps y -> a y + b modulo 7 (Galois; from memory,
to be cited). So each step acts as one of those maps, and the graph on the cosets is one of finitely many 7 by 7 matrices M.
`hall7.py` goes through them and works out det(M^2 + 2M - I) exactly.

**The lines.**
- H1 (0.95, worked out by hand): no choice of kind I (three involutions, each acting as the identity or as y -> -y + b) has det = 0.
  By hand: such a matrix has the eigenvalues t + |z| and t - |z|, where t is the number of steps that act as the identity and z a sum
  of 3 - t seventh roots of unity; -1 - root 2 would need |z|^2 = 3 + 2 root 2 (t = 0), which is not in the field of cos(2 pi/7), or
  |z| above 2 with two roots (t = 1).
- H2 (0.70, a guess; by hand only where x acts as a translation or a reflection): no choice of kind II (the involution as before; x any
  of the 42 maps, with its inverse) has det = 0.
If both hold the statement is proved as far as the argument is right; the argument is not tested by the run.

**I have run nothing of `hall7.py`.** Its control (a made-up matrix with the roots, and the identity matrix) is part of its print-out.

**The programs as they stand at the seal (SHA-256).**
- `hall7.py`: 5d50ece3be5181f41c41ac3b71c854265a96a62334a788c86e11f8e1e18665bb
- `score-hall7.py`: 1bd393b0460b817b3b950f116563b1320d2e0a9ddba69f588f87783f79b21b7b
