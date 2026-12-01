"""builds test22c.py from test22b.py: the clauses of the statements added after the reports (their names begin with
"A:"), and the mode named636 (the second referee's eleven pairs with 130636).  Changes nothing else."""
src = open('test22b.py', encoding='utf-8').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:70], src.count(old))
    src = src.replace(old, new)

rep("import tables22 as tb\n", "import tables22 as tb\nimport tables22c as tc\n")
# (F.4+), S22+ (III): Lh1, Exc
rep("""                NPU[nm] = 128 + capU
""", """                NPU[nm] = 128 + capU
                capU1 = tb.Li(u_) + tc.Lh1(u_)
                check(rest <= capU1, 'A: F22 (F.4+) |N\\'(%s) minus E| <= Li + Lh1' % nm, (info, u_, rest, capU1))
                exo_, idxo_, iso_ = exc_count(dU)
                check(exo_ <= capU1, 'A: S22+ |Exc(%s)| <= Li + Lh1 for two odd classes' % nm, (info, u_, exo_, capU1))
                mx('A: Exc(A) for two odd classes', exo_)
                NPU1[nm] = (capU1, exo_, int(dU['Np'].sum()))
""")
rep("        NPU = {}\n", "        NPU = {}\n        NPU1 = {}\n")
# first referee's E1: eta injective when A is one full group of five even sizes
rep("""        s_1 = int(inP.sum())
""", """        s_1 = int(inP.sum())
        if inside2 and size_of[rp2[0]] >= 4:
            check(pc['etaS'] == pc['S'] and pc['S'] <= int(datA['Np'].sum()), 'A: S22+ eta injective on S, |S| <= |N\\'(A)|, when A is one full group of five even sizes', info)
        if inside and size_of[rp[0]] >= 4:
            check(pc['eta2S'] == pc['S'] and pc['S'] <= int(datA2['Np'].sum()), 'A: S22+ eta\\' injective on S, |S| <= |N\\'(A\\')|, when A\\' is one full group of five even sizes', info)
""")
# H22 (b+)
rep("""                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432 + 146,""", """                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432, 'A: H22 (b+) |Z(C)| <= 8432 under (6,6,4,4,2) when P u P\\' is a class of four', (info, zc))
                    check(yc <= {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}.get(splitC, 10 ** 9), 'A: H22 (b+) |Y(C)| <= 0, 24, 22, 32 by row', (info, splitC, yc))
                    mx('A: (6,6,4,4,2), P u P\\' a class of four: Z(C) (at most 8432)', zc)
                    mx('A: (6,6,4,4,2), P u P\\' a class of four: Y(C)', yc)
                if s5 == (6, 4, 4, 4, 4):
                    # Remark R22' (3+): if |S| > 1920 and |E(A)| > 26, P and P' are congruent as multisets modulo 7^l
                    if pc['S'] > 1920 and int(datA['E'].sum()) > 26:
                        l7 = lib22.live_levels(A, n, 7)[0]
                        q7 = 7 ** l7
                        check(sorted(p % q7 for p in P) == sorted(p % q7 for p in P2), 'A: R22\\' (3+) P and P\\' congruent modulo 7^l when |S| > 1920 and |E(A)| > 26', info)
                        STAT['A: [number] multisets with |S| > 1920 and |E(A)| > 26 (case a)'] += 1
                    if pc['BAD'] == 131498:
                        l7 = lib22.live_levels(B, n, 7)[0]
                        q7 = 7 ** l7
                        check(len(set(p % q7 for p in P + P2)) == 1 and sum(1 for b in B if b % q7 == P[0] % q7) == 4, 'A: R22\\' (3+) with 131498, P u P\\' is one class of four modulo 7^l', info)
                        STAT['A: [number] multisets with 131498'] += 1
                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432 + 146,""")
# S22+ (II)
rep("""            mx('%s, P in one class, P\\' in another: S (at most 256)' % (s5,), pc['S'])
""", """            mx('%s, P in one class, P\\' in another: S (at most 256)' % (s5,), pc['S'])
            check(pc['S'] <= 128, 'A: S22+ (II) |S| <= 128', (info, pc['S']))
            s_1b = int(inP2.sum())
            check(s_1 <= 2 and s_1b <= 2, 'A: S22+ (II) at most 2 signings of S with eta in Pure(A), and with eta\\' in Pure(A\\')', (info, s_1, s_1b))
            if s_1 or s_1b:
                check(pc['S'] <= 28, 'A: S22+ (II) |S| <= 28 if such a signing exists', (info, pc['S']))
                STAT['A: [number] multisets of case II with a signing of S whose eta is in Pure'] += 1
            mx('A: P in one class, P\\' in another: S (at most 128)', pc['S'])
""")
# S22+ (III)
rep("""            check(pc['S'] <= 2 * tb.split_worst(tuple(sizes_sorted)), 'S22 (III) |S| <= the number of the list for a split pair', (info, pc['S']))
""", """            check(pc['S'] <= 2 * tb.split_worst(tuple(sizes_sorted)), 'S22 (III) |S| <= the number of the list for a split pair', (info, pc['S']))
            side = 'A' if not inside2 else 'A\\''
            cap1_, exo1_, np1_ = NPU1[side]
            check(pc['S'] <= np1_ + exo1_ and np1_ + exo1_ <= 128 + 2 * cap1_, 'A: S22+ (III) |S| <= |N\\'| + |Exc| <= 128 + 2 (Li + Lh1) for the side of the split pair', (info, pc['S'], np1_, exo1_, cap1_))
            check(pc['S'] <= 128 + 2 * tc.split_worst1(tuple(sizes_sorted)), 'A: S22+ (III) |S| <= the sharper number of the list', (info, pc['S']))
            mx('A: %s, a pair over two classes: S (at most %d)' % (s5, 128 + 2 * tc.split_worst1(tuple(sizes_sorted))), pc['S'])
""")
rep("""        check(pc['BAD'] <= tb.TOT(s5), 'R22 (ii), (iii) Bad minus F_0 <= the number of the list', (info, pc['BAD']))
""", """        check(pc['BAD'] <= tb.TOT(s5), 'R22 (ii), (iii) Bad minus F_0 <= the number of the list', (info, pc['BAD']))
        check(pc['S'] + 4 * xc <= tc.M1(s5), 'A: H22 (c+) |S| + 4 x_C <= the sharper M_s', (info, pc['S'], xc))
        check(pc['BAD'] <= tc.TOT1(s5), 'A: R22 (iii+) Bad minus F_0 <= the sharper number of the list', (info, pc['BAD']))
        mx('A: %s: Bad minus F_0 (sharper number %d)' % (s5, tc.TOT1(s5)), pc['BAD'])
""")
# second referee's E3, in the branch of the other multisets
rep("""        if lib22.live_levels(B, n, 5) == []:
            check(np.array_equal(NpB, pc['_E']), 'R22 (v) no live level of 5: N\\'(B) = E(B)', info)
""", """        if lib22.live_levels(B, n, 5) == []:
            check(np.array_equal(NpB, pc['_E']), 'R22 (v) no live level of 5: N\\'(B) = E(B)', info)
        if s5 in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2)):
            q5_ = 5 ** i5
            ten = [r for r, v in cls5.items() if len(v) == 10][0]
            capn = 1920 if s5 == (10, 4, 4, 2, 2) else 1808
            for pair_, dat_, et_, nm_ in ((P2, datA, pc['etaS'], 'A'), (P, datA2, pc['eta2S'], 'A\\'')):
                if all(p % q5_ == ten for p in pair_):
                    ex_, idx_, is_ = exc_count(dat_)
                    check(ex_ == 0 and et_ == pc['S'] and pc['S'] <= int(dat_['Np'].sum()) <= capn, 'A: R22 (vii) a pair inside the class of ten: Exc empty, |S| <= |N\\'| <= 1920 resp. 1808', (info, nm_, pc['S']))
                    check(pc['S'] + 4 * xc + pc['NP'] <= 10254, 'A: R22 (vii) (H) holds when a pair lies inside the class of ten', (info, pc['S'], xc, pc['NP']))
                    STAT['A: [number] multisets with a pair inside the class of ten, list %s' % (s5,)] += 1
                    mx('A: a pair inside the class of ten, list %s: S + 4 x_C + N\\'(B) (at most 10254)' % (s5,), pc['S'] + 4 * xc + pc['NP'])
                    mx('A: a pair inside the class of ten, list %s: S (at most %d)' % (s5, capn), pc['S'])
                    break
""")
# the mode named636
rep("""    elif MODE == 'named':
""", """    elif MODE == 'named636':
        from collections import Counter as _C
        R636 = [56905, 25965, 19496, 81962, 79112, 84641, 49103, 52220, 55094, 91979, 18203]
        _c3 = _C(b % 3 for b in R636)
        B = sorted(R636 + R636, key=lambda b: (-_c3[b % 3], b % 3, b))
        pc = analyse(B, 93555, 'named636')
        print('NAMED636 the second referee\\'s eleven pairs %s on Z_93555: Bad minus F_0 = %d = %d + %d + %d + %d (T + S + W + N\\'); X_W = %d; in all %d bad signings' % (R636, pc['BAD'], pc['T'], pc['S'], pc['W'], pc['NP'], pc['XW'], pc['BAD'] + 705432))
        assert pc['BAD'] == 130636 and pc['BAD'] == pc['T'] + pc['S'] + pc['W'] + pc['NP']
    elif MODE == 'named':
""")
open('test22c.py', 'w', encoding='utf-8').write(src)
print('test22c.py written', len(src))

# the second referee's E4: R10's Lemma W (2) for the row (10,4,4)
src = open('test22c.py', encoding='utf-8').read()
old = "        check(yc <= cap, 'W22 |Y(C)| <= cap of the row %s' % (splitC,), (info, yc))\n"
assert src.count(old) == 1, src.count(old)
src = src.replace(old, old + "        if splitC == (10, 4, 4):\n            check(yc <= 170, 'A: X146 |Y(C)| <= 170 in the row (10,4,4) (R10\\'s Lemma W (2))', (info, yc))\n        check(zc <= 8432 + 146, 'A: X146 |Z(C)| <= 8578', (info, zc))\n")
open('test22c.py', 'w', encoding='utf-8').write(src)
print('clause X146 added')
