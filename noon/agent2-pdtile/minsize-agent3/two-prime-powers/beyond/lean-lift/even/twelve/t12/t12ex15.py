"""Role T12: ALL multisets of twelve elements on Z_15 with a given 3-split, up to the translations by 5 and 10 and the unit 11
(the class of the first size is put at 0 modulo 3, the second at 1, the third at 2; every multiset of residues modulo 5
in each class; for two classes of equal size the lists are taken in order. Nothing is lost: x -> x + 10 turns the classes modulo 3 and x -> 11x exchanges the classes 1 and 2, and both keep the residues modulo 5).
Same assertions as t12test.py (on Z_15 there is no III: 9 does not divide 15).   usage: t12ex15.py SECONDS a,b,c [a,b,c ...]   (three sizes each, 0 for an empty class)"""
import sys, time, itertools
import t12test as T
lim = float(sys.argv[1]); t0 = time.time(); done = []; stopped = None
for arg in sys.argv[2:]:
    pat = tuple(int(x) for x in arg.split(',')); cnt = 0
    lists = [list(itertools.combinations_with_replacement(range(5), s)) for s in pat]
    def el(t, r): return (10 * t + 6 * r) % 15
    for c0 in lists[0]:
        for c1 in lists[1]:
            for c2 in lists[2]:
                if pat[1] == pat[2] and c2 < c1: continue
                if pat[0] == pat[1] and c1 < c0: continue
                B = [el(0, r) for r in c0] + [el(1, r) for r in c1] + [el(2, r) for r in c2]
                T.analyse(B, 15); cnt += 1
        if time.time() - t0 > lim: stopped = (arg, cnt); break
    if stopped: break
    done.append('%s: %d' % (tuple(x for x in pat if x), cnt))
T.report('ALL multisets of twelve elements on Z_15 with the 3-splits named, up to the translations by 5, 10 and the unit 11; multisets by split %s: %s' % ('; '.join(done), 'COMPLETE' if not stopped else 'STOPPED BY THE CLOCK in %s after %d' % stopped))
print('seconds: %.0f' % (time.time() - t0))
