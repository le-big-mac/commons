"""one-off edit of sptest2.py: the family 'cross' (an attempt at two signings with one eta where Lemma SP (I) says there are none)"""
t = open('sptest2.py').read()
a = "        else: raise SystemExit('unknown family')\n        done += 1\n"
b = '''        elif fam == 'cross':
            # Z_1155: A = C + P is one full group (4,4,4,4,2,2,2) modulo 7 and one full group (2^11) modulo 11, the two elements of P in two
            # classes of each; P' is congruent to P modulo 7 element by element and modulo 11 crosswise (or the other way round)
            l, kind, kw = placements[int(rng.integers(len(placements)))]
            C, P, Pp = build(rng, 105, l, kind, seven='rand', **kw)
            s7 = [int(v) for v in rng.permutation(7)]; r7 = [s7[k] for k in (0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5, 6, 6)]
            while True:
                perm = rng.permutation(22); r7A = [r7[k] for k in perm]
                if r7A[20] != r7A[21]: break
            s11 = [int(v) for v in rng.permutation(11)]
            while True:
                perm = rng.permutation(22); r11A = [s11[k // 2] for k in perm]
                if r11A[20] != r11A[21]: break
            A = C + P; A = [crt([A[k] % 3, A[k] % 5, r7A[k], r11A[k]], [3, 5, 7, 11]) for k in range(22)]
            sw = done % 2
            Pp = [crt([2, Pp[0] % 5, r7A[20 + sw], r11A[21 - sw]], [3, 5, 7, 11]), crt([2, Pp[1] % 5, r7A[21 - sw], r11A[20 + sw]], [3, 5, 7, 11])]
            run(A[:20], A[20:], Pp, 1155, 'cross-%d-%d' % (seed, done), 'A (4,4,4,4,2,2,2) modulo 7 and (2^11) modulo 11, P\\' crosswise modulo %d' % (7 if sw else 11))
        else: raise SystemExit('unknown family')
        done += 1
'''
assert t.count(a) == 1; t = t.replace(a, b)
a2 = " mixed     the families of sptest.py on Z_105 and Z_1155 with all four choices at 7\n"
b2 = a2 + " cross     Z_1155: A = C + P one full group (4,4,4,4,2,2,2) modulo 7 and (2^11) modulo 11, the elements of P in two classes of each,\n           P' congruent to P straight modulo one of 7, 11 and crosswise modulo the other (an attempt at two signings with one eta)\n"
assert t.count(a2) == 1; t = t.replace(a2, b2)
open('sptest2.py', 'w').write(t); print('done')
