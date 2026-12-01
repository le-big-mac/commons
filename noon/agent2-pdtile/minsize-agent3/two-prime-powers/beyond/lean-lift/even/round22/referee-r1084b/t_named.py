# the named multisets of the text (Remark L and part 3), counted from the definition by rf_lib
import sys, time
import numpy as np
import rf_lib as L

def report(name, n, B):
    t = time.time()
    B = sorted(B)
    P = L.pieces22(B, n)
    f0 = int(P['f0'].sum())
    bad = int(P['bad'].sum())
    E, Sp, IIIo, Np = int(P['E'].sum()), int(P['Sp'].sum()), int(P['IIIo'].sum()), int(P['Np'].sum())
    SX, SY, SZD = int(P['SX'].sum()), int(P['SY'].sum()), int(P['SZD'].sum())
    cover = P['E'] | P['Sp'] | P['IIIo'] | P['Np']
    out = P['bad'] & ~P['f0']
    assert np.array_equal(cover, out), 'cover is not Bad minus F_0'
    assert not (P['low'] & ~P['N']).any(), 'Lemma T first case fails'
    # overlaps among the four sets
    mult = P['E'].astype(np.int8) + P['Sp'] + P['IIIo'] + P['Np']
    ov = {k: int((mult == k).sum()) for k in (2, 3, 4)}
    print(f'{name}: Z_{n}, split {P["sizes"]} at level {P["j0"]}: bad {bad} (F_0 {f0}); E {E}, S\' {Sp} = {SX} + {SY} + {SZD} '
          f'(S_X, S_Y, S_ZD), III° {IIIo}, N\' {Np}; outside F_0 {bad - f0}; sum of the four {E + Sp + IIIo + Np}; '
          f'in 2, 3, 4 of the four sets: {ov[2]}, {ov[3]}, {ov[4]}; S\' and N\': {int((P["Sp"] & P["Np"]).sum())} common; '
          f'|S\' u N\'| {int((P["Sp"] | P["Np"]).sum())}; first bad at {P["first"]}; {time.time() - t:.1f} s', flush=True)
    return P

def pairs(lst):
    return [b for b in lst for _ in range(2)]

which = sys.argv[1] if len(sys.argv) > 1 else 'all'
if which in ('all', 'a'):
    report('Remark L (1) on Z_8505 [text: 832472; 100800 + 17592 + 1800 + 6848]', 8505,
           pairs([2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020]))
    report('part 3: planner re-levelled on Z_8505 [text: 832316; 100800 + 17592 + 288 + 8204]', 8505,
           pairs([540, 2431, 2436, 3162, 3404, 5373, 6320, 7048, 7290, 7309, 8272]))
    report('built for S_Y on Z_15 [text: S\' 1680 = 0 + 1680 + 0, N\' 6006, in all 813918]', 15,
           [0] * 10 + [1, 1, 4, 4, 5, 5, 5, 5, 7, 7, 13, 13])
    report('built for S_X on Z_15 [text: S\' 1792 = 1792 + 0 + 0, N\' 6336, in all 814360]', 15,
           [3, 3, 5, 5, 5, 5, 6, 6, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 12, 12])
    report('planner modulo 105 [text: 814724; S\' 288 = 136 + 128 + 24, N\' 8204]', 105,
           [12, 12, 13, 13, 15, 15, 16, 16, 18, 18, 20, 20, 21, 21, 44, 44, 45, 45, 64, 64, 82, 82])
    report('search on Z_1155 [text: 814880]', 1155,
           [63, 63, 70, 70, 81, 81, 145, 145, 219, 219, 237, 237, 276, 276, 340, 340, 425, 425, 680, 680, 820, 820])
if which in ('all', 'b'):
    report('Remark L (1) on Z_93555 [text: 832474; N\' 6850]', 93555,
           pairs([36234, 61975, 2675, 20661, 37910, 30618, 22116, 74620, 57835, 58617, 93070]))
    report('Remark L (2) on Z_93555 [text: 832318; 100800 + 17592 + 288 + 8206]', 93555,
           pairs([66825, 81918, 51570, 88212, 44961, 41068, 27946, 84817, 66844, 20414, 23330]))
