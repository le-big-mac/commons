"""R886, after the reports: second one-off edit of the programs (run through the wrapper; computes nothing):
lib886.py: the consequence of Statement U16 (iii') for B one full group (6,4,4,4,4) with Y its class of six (|S'| <= 418, at most 128432);
test886.py: the family y6 (B one full group (6,4,4,4,4), Y its class of six, X and X' at random in the four classes of four);
arith886.py: the numbers 418, 128432, 130430, 8960; part2-add.md: one sentence made plainer."""
def sub(s, old, new):
    assert s.count(old) == 1, (old[:60], s.count(old)); return s.replace(old, new)
l = open('lib886.py').read()
l = sub(l, "        assert r['III'] == 16192 or r['III'] <= 16096, ('Remark R: 16192 or at most 16096', B, n, r['III'])\n", """        assert r['III'] == 16192 or r['III'] <= 16096, ('Remark R: 16192 or at most 16096', B, n, r['III'])
        if r['LB'] == (6, 4, 4, 4, 4):
            k = 1
            while not (len(set(b % 5 ** (k - 1) for b in B)) == 1 and len(set(b % 5 ** k for b in B)) == 5): k += 1
            r['y6'] = len(set(b % 5 ** k for b in BY)) == 1
            if r['y6']: assert r['i1'] is None and r['n1'] <= 8 and r['Sp'] <= (290 if both else 418) and r['out'] <= 128432, ('U16 (iii\\'): B (6,4,4,4,4) with Y its class of six', B, n, r)
""")
open('lib886.py', 'w').write(l)
t = open('test886.py').read()
t = sub(t, "    elif f == 'h6':\n", """    elif f == 'y6':
        if rng.random() < 0.5:
            pp = spread([2, 2, 2, 2]); rng.shuffle(pp); xs = [pp[i // 2] + 1 for i in range(16)]
        else:
            xs = [c + 1 for c in spread([4, 4, 4, 4])]; rng.shuffle(xs)
        perm = list(range(5)); rng.shuffle(perm)
        return [perm[x] for x in xs + [0] * 6]
    elif f == 'h6':
""")
t = sub(t, "    st['S886+: unions of the kinds", "    if r.get('y6'): st['B one full group (6,4,4,4,4) with Y its class of six (U16 (iii\\') asserted: n1 <= 8, |S\\'| <= 418 or 290)'] += 1; mx['B (6,4,4,4,4) with Y its class of six: largest |S\\'|'] = max(mx['B (6,4,4,4,4) with Y its class of six: largest |S\\'|'], r['Sp'])\n    st['S886+: unions of the kinds")
open('test886.py', 'w').write(t)
a = open('arith886.py').read()
a = sub(a, "print('all asserted (after the reports)')\n", """assert (11 + 11) * 8 + 22 * 22 // 2 == 418 and E + III + 418 + 8206 == 128432 and 128524 - 128432 == 92 and E + III + S2 + 7998 == 130430 and (32 * 32 - 24 * 24) * 20 == 8960
print('Statement U16 (iii\\'), not special: 418; B (6,4,4,4,4) with Y its class of six at most 128432, 92 fewer than 128524; Theorem R886+ (v): 130430; both classes of eight on one level, O(K) empty: 8960')
print('all asserted (after the reports)')
""")
open('arith886.py', 'w').write(a)
p = open('part2-add.md').read()
p = sub(p, "C′ and K lie in one class modulo 3^a (a < a′; and a < b, where K lies in one class modulo 3^(a′) by the hypothesis of (b), or the bound 8·70·20 is used), so all their signings of sum 0 are bad at 3^a, where O(C) is bad: exactly 8·70·20 = 11200 triples (at most that in every case).", "C′ lies in one class modulo 3^a (a < a′), and so does K if it lies in one class modulo 3^(a′); then all their signings of sum 0 are bad at 3^a, where O(C) is bad: exactly 8·70·20 = 11200 triples; in every case at most that.")
open('part2-add.md', 'w').write(p)
print('lib886.py, test886.py, arith886.py, part2-add.md edited')
