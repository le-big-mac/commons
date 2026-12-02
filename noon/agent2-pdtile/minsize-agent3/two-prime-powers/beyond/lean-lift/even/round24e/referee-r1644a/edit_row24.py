s = open('t_row24.py').read()
old = '''def placements(s, kind):
    P = [(y, z) for y in V4 for z in V4 if all(y[t] + z[t] <= s[t] for t in range(5))]
    if kind == 'maxF':
        m = max(rf.F(s, y, z) for y, z in P); return random.choice([p for p in P if rf.F(s, *p) == m])
'''
new = '''_PC = {}
def placements(s, kind):
    if s not in _PC:
        P = [(y, z) for y in V4 for z in V4 if all(y[t] + z[t] <= s[t] for t in range(5))]
        Q = [p for p in P if rf.even_proper(s, p[0]) and rf.even_proper(s, p[1])]   # F is largest among these (ref_arith.out)
        fv = [rf.F(s, *p) for p in Q]; m = max(fv)
        _PC[s] = (P, [p for p, f in zip(Q, fv) if f == m])
    P = _PC[s][0]
    if kind == 'maxF':
        return random.choice(_PC[s][1])
'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    r = rl.analyze(n, C, Y, Z, name, out)\n    nrun += 1\n"
new2 = "    t1 = time.time()\n    r = rl.analyze(n, C, Y, Z, name, out)\n    nrun += 1\n    print(nrun, 'n =', n, name, 'seconds', round(time.time() - t1, 1)); sys.stdout.flush()\n"
assert s.count(old2) == 1
s = s.replace(old2, new2)
open('t_row24.py', 'w').write(s)
