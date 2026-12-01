"""The named multisets, counted from the definitions with rf.py."""
import sys, time
import rf
named = [
 ("the text's multiset of Proposition 7", [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315], 405),
 ("Remark 13's example", [0, 7, 11, 33, 35, 42, 55, 70, 77, 105, 133, 140, 168, 175, 176, 198, 203, 220], 231),
 ("T18's multiset with 57604, (6,6,6)", [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
 ("the text's search multiset (6,6,6), sizes (6,6,2,2,2)", [822, 822, 1355, 1355, 1463, 1463, 1519, 1519, 1571, 2004, 2004, 2347, 2347, 2381, 2502, 2502, 2689, 2689], 2835),
 ("the class of eighteen of the record of twenty-two", [38207, 38207, 44540, 44540, 60401, 60401, 65930, 65930, 67814, 67814, 70931, 70931, 73805, 73805, 91979, 91979, 93047, 93047], 93555),
]
which = sys.argv[1:] and [int(a) for a in sys.argv[1:]] or range(len(named))
for i in which:
    name, C, n = named[i]
    t = time.time()
    r = rf.analyse(C, n, want_sets=True)
    sizes5 = sorted([sum(1 for c in C if c % 5 == a) for a in range(5)], reverse=True)
    print(name, '| Z_%d' % n, '| first split', r['split'], 'level', r['j1'], '| sizes mod 5', sizes5)
    print('   bad signings', r['Bad'], '; outside sum 0', r['Bad-F0'], "; |N'(C)|", r['Np'], '; |Z(C)| =', r['Z'], '; E', r.get('E'), '; Z and E', r.get('Z&E'),
          "; |S'|", r.get('Sp'), '; s_C', r.get('s'), '; |Z_III|', r['ZIII'], '; Z_III outside E and S\'', r.get('ZIIIonly'), '; |III minus F_0|', r['III-F0'],
          "; |Z and N'|", r['Z&Np'], "; Bad minus (F_0 u N')", r['Bad-F0-Np'], '; Lemma 1 holds:', r['L1a'] and r['L1b'] and r['L1c'], '; seconds %.1f' % (time.time() - t))
    if i == 1:
        import numpy as np
        idx = np.flatnonzero(r['_Z'] & r['_Np'])
        for s in idx:
            print('   a signing of Z and N\': sum', int(r['_tot'][s]), 'bad at', [d for d, b in r['_bad'].items() if b[s]])
    sys.stdout.flush()
