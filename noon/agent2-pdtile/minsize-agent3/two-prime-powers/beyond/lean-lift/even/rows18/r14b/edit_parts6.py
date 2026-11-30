p = open('part3.md').read()
for k in ('1', '2', '3'):
    a = '@@test-fam-%s.out@@' % k; assert a in p; p = p.replace(a, '@@brief:test-fam-%s.out@@' % k, 1)
a = "Output of the run with seed 1 (720 seconds; the version before (K°); `test-fam-1.out`):"
b = "Of the runs with seeds 1, 2, 3 I copy the first two lines and the lines on the number of bad signings outside sum 0, on X_N and on S′_0 \\ N′(B) (the whole outputs, with the 3-splits of the class of fourteen, the moduli and all largest values, are the files named; the output of the run with seed 4, the last version of the test, is copied whole below). The keys: \"K\" for multisets with (K), \"K0 only\" for (K°) without (K), \"neither\" for multisets that violate (K°); in the run with seed 1, made before (K°) was written, \"K\" and \"notK\".\n\nThe run with seed 1 (720 seconds; `test-fam-1.out`):"
assert a in p; p = p.replace(a, b, 1)
a = "Output of the run with seed 2 (600 seconds; with (K°); `test-fam-2.out`; the keys are \"K\" for multisets with (K), \"K0 only\" for (K°) without (K), \"neither\"):"
b = "The run with seed 2 (600 seconds; with (K°); `test-fam-2.out`):"
assert a in p; p = p.replace(a, b, 1)
a = "Output of the run with seed 3 (with the assertions for Lemma V (2), (3); `test-fam-3.out`):"
b = "The run with seed 3 (540 seconds; with the assertions for Lemma V (2), (3); `test-fam-3.out`; its lines on Lemma V are copied too):"
assert a in p; p = p.replace(a, b, 1)
a = "So (K) holds for about three multisets in ten, and S\\*(C) ≠ ∅ for about one in ten."
b = "The numbers of multisets with (K), with (K°) and with S\\*(C) ≠ ∅ are in the second line of each output."
assert a in p; p = p.replace(a, b, 1)
a = "then, with probability about 0.6, one change that breaks a pair"
b = "then, with probability 0.6 (the program's constants: 0.35, 0.15, 0.1 for the three kinds), one change"
assert a in p; p = p.replace(a, b, 1)
a = "8974 of Theorem 2 (under (K), under (K°) without (K), and by multisets that satisfy neither only if the lines above show it);"
b = "8974 of Theorem 2 (under (K), and under (K°) without (K); the largest count met among the multisets that violate (K°) is in the lines \"neither bad outside F_0\");"
assert a in p; p = p.replace(a, b, 1)
open('part3.md', 'w').write(p)
s = open('assemble.py').read()
a = "def rep(m):\n    key = m.group(1)\n"
b = '''def brief(name):
    L = [l.rstrip('\\n') for l in open(name)]
    keep = L[:2] + [l for l in L[2:] if ('bad outside F_0 = ' in l) or (' X_N = ' in l) or ('S_0 outside' in l) or ("N'(B) > 512" in l) or ('S*(C) not empty' in l)]
    return '\\n'.join(cut(l) for l in keep)
def rep(m):
    key = m.group(1)
    if key.startswith('brief:'): return brief(key[6:])
'''
assert a in s; s = s.replace(a, b, 1)
open('assemble.py', 'w').write(s); print('ok')
