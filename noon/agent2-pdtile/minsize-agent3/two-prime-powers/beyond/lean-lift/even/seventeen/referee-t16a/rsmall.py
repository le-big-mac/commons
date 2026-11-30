# Referee: the structure ((3,3,2^5); 0) of 7 with the classes of 5 that its two signings need: (5,5,2,2,2)
import rlib, rcheck
r5 = [2, 3, 4, 2, 3, 4] + [0, 1] * 5
r7 = [0, 0, 0, 1, 1, 1] + [2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
B = [rlib.crt((a, b), (5, 7)) for a, b in zip(r5, r7)]
f, fo, fr, info = rcheck.analyse(B, 35)
print('((3,3,2^5); 0) at 7, (5,5,2,2,2) at 5, Z_35 %s: %s; failures %s %s %s' % (sorted(B), {k: info[k] for k in ('Np', 'N5', 'E5', 'N7c', 'N7x', 'o7', 's5', 's7')}, f, fo, fr))
# the same with the two classes of five spread again modulo 25: E_5 and N_7c together
r25 = [2, 3, 4, 2, 3, 4] + [0 + 5 * i for i in range(5)] + [1 + 5 * i for i in range(5)]
r7 = [0, 0, 0, 1, 1, 1] + [2, 3, 4, 5, 6] + [2, 3, 4, 5, 6]
B = [rlib.crt((a, b), (25, 7)) for a, b in zip(r25, r7)]
f, fo, fr, info = rcheck.analyse(B, 175)
print('the same with the classes of five spread modulo 25, Z_175 %s: %s; failures %s %s %s' % (sorted(B), {k: info[k] for k in ('Np', 'N5', 'E5', 'N7c', 'N7x', 'o5', 'o7', 's5', 's7', 'live')}, f, fo, fr))
