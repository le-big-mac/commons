s = open('frame24.py').read()
a = "    assert nZ <= 32872, 'Z20 Theorem 7'\n"
b = a + "    if splitC == [16, 2, 2]:\n        assert nZ <= 32362, 'Lemma Y20: 32362'\n"
assert a in s; s = s.replace(a, b)
a = "    res['AA'] = int(aA.sum()); res['AAb'] = int(aAb.sum())\n"
b = a + "    res['LA'] = int((~aA[idxA]).sum()); res['LAb'] = int((~aAb[idxAb]).sum())     # the signings of N' outside A(.)\n"
assert a in s; s = s.replace(a, b)
a = "        lp = lab[20:22]; lq = lab[22:]\n"
b = a + """        # Lemma V22: A or A' in one group of 5 with two classes of odd size
        V22 = {(5, 5, 4, 4, 4): 610, (6, 5, 4, 4, 3): 60, (6, 6, 4, 3, 3): 72}
        for nm, labs, LX, NX in (('A', lab[:22], res['LA'], len(idxA)), ('Ab', lab[:20] + lab[22:], res['LAb'], len(idxAb))):
            szX = tuple(sorted((labs.count(t) for t in range(max(lab) + 1)), reverse=True))
            if szX in V22:
                assert LX <= V22[szX] and NX <= 1124, ('Lemma V22', szX, LX, NX)
                res['V22' + nm] = (szX, LX)
"""
assert a in s; s = s.replace(a, b)
a = "                assert total_out <= 500926 or nZ > 32428, 'Theorem R24 (beta)'\n"
b = "                assert total_out <= 500662, 'Theorem R24 (beta)'\n"
assert a in s; s = s.replace(a, b)
a = "                assert nS <= 5174, 'U22 4 (4)'\n                assert total_out <= 335920 + 4 * nZ + 5174 + 30928\n"
b = "                assert nS <= 2248 and total_out <= 500584, 'Theorem R24 (delta=): 2248, 500584'\n"
assert a in s; s = s.replace(a, b)
open('frame24.py', 'w').write(s)
t = open('summary.py').read()
a = "no5 = [r for r in rows if 'list5' not in r]\n"
b = "v22 = [r for r in rows if 'V22A' in r or 'V22Ab' in r]\nprint('multisets with A or A\\' of the lists of Lemma V22: %d; (list, signings of N\\' outside A(.)) met: %s' % (len(v22), sorted(set([r['V22A'] for r in v22 if 'V22A' in r] + [r['V22Ab'] for r in v22 if 'V22Ab' in r]))))\nc16 = [r for r in rows if r['splitC'] == [16, 2, 2]]\nprint('multisets whose class C has the 3-split (16,2,2): %d; the largest |Z(C)| among them: %s' % (len(c16), max([r['Z'] for r in c16] or [0])))\n" + a
assert a in t; t = t.replace(a, b)
open('summary.py', 'w').write(t)
print('RESULT: frame24.py and summary.py patched')
