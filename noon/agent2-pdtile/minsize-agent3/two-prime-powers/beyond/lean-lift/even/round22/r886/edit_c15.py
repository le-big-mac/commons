"""one-off edit of census15c.py (run through the wrapper; computes nothing): the largest |S' u N'| on Z_15 by heavy list of class sizes"""
s = open('census15c.py').read()
old = """        ntr += Sp.size
"""
new = """        ntr += Sp.size
        lists = np.sort(size, axis=2)[:, :, ::-1]; U = Sp + N5 - Ov
        for H in HEAVY:
            mask = np.all(lists == np.array(H)[None, None, :], axis=2)
            if mask.any():
                a2 = np.where(mask, U, -1); i, j = np.unravel_index(a2.argmax(), a2.shape)
                if a2[i, j] > bylist.get(H, (-1,))[0]: bylist[H] = (int(a2[i, j]), ([int(v) for v in KX[i]], [int(v) for v in KY[j]], list(kz), int(Sp[i, j]), int(N5[i, j]), int(Ov[i, j])))
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "    best = {'S': (-1, None), 'S+N': (-1, None), 'union': (-1, None)}; ntr = 0\n"
assert s.count(old) == 1; s = s.replace(old, old + "    bylist = {}\n")
old = "    print('   largest |S\\' u N\\'| on Z_15: %d at %s' % best['union'], flush=True)\n"
assert s.count(old) == 1
s = s.replace(old, old + "    for H in HEAVY:\n        if H in bylist: print('      list %s: largest |S\\' u N\\'| on Z_15: %d at %s' % (H, bylist[H][0], bylist[H][1]), flush=True)\n")
old = "for arg in sys.argv[1:]:\n"
assert s.count(old) == 1
s = s.replace(old, "HEAVY = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)]\n" + old)
open('census15c.py', 'w').write(s); print('census15c.py edited')
