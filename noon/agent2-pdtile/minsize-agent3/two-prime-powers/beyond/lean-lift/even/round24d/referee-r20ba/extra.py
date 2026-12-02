"""soft checks (counted, not asserted) of three sentences that are NOT in R20b's text:
 (x1) in (alpha), (beta): S_1 = S_5 as sets (the referee's remark);
 (x2) R20a's Lemma SP (0): eta is one-to-one on S minus S_5, and |S minus S_5| <= min(|A(A)|, |A(A')|);
 (x3) R20a's Lemma SP (i): in (beta'), (gamma), (delta1): eta one-to-one on S and |S| <= min(|A(A)|, |A(A')|) <= 514."""
import numpy as np


def soft(res, i):
    q = 5 ** i
    X = res['_']
    S, badII, SMask = X['S'], X['badII'], X['SMask']
    S5 = np.zeros(1 << 24, bool)
    for e, idx in badII.items():
        if e % q == 0:
            S5[idx[SMask[idx]]] = True
    inS5 = S5[S]
    out = {}
    pl = res['placement']
    fails = []
    nA = []
    for name in ('A', 'Ap'):
        s = X['sets'][name]
        es = s['map'](S)
        AU = np.zeros(1 << 22, bool)
        for e in s['bad']:
            if e > 1 and e % 5:
                AU |= s['bad'][e]
        AU &= ~s['F0']
        nA.append(int(AU.sum()))
        rest = es[~inS5]
        if len(np.unique(rest)) != len(rest):
            fails.append('x2 one-to-one ' + name)
        if not AU[rest].all():
            fails.append('x2 into A ' + name)
        if pl in ('alpha', 'beta'):
            S1 = (s['bad'][q] & ~s['F0'])[es]
            if not (S1 == inS5).all():
                fails.append('x1 ' + name)
    if len(S) - int(inS5.sum()) > min(nA):
        fails.append('x2 number')
    if pl in ("beta'", 'gamma', 'delta1'):
        if res['twiceA'] or res['twiceAp'] or len(S) > min(nA) or len(S) > 514:
            fails.append('x3')
    return fails
