p = '/home/agent3/lean/lift-check/even/fifteen/t14/revise.py'; s = open(p).read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
sub("Nothing above 4044 there, as in every earlier search on such moduli (first round of part 3: Z_45, Z_135, Z_225, Z_405, Z_675, Z_105, Z_189, Z_315, Z_525, Z_1215; the moduli with more than 4044 in all my outputs are Z_945, Z_2835, Z_4725).",
    "Nothing above 4044 there. @@MODSENT@@")
sub("56 pairs are met and not exceeded, always with the 3-splits that the proof names (two multisets (2,2,2) at different split levels, once (2,2,2) with (3,3)).",
    "56 pairs are met and not exceeded; the climbs that ended at 56 always had two multisets with a bad signing outside F_0 at different split levels, both of 3-split (2,2,2), or, in the first run only, one (2,2,2) and one (3,3): the cases of the proof with j_1 < j_1′.")
sub("teA = pick('test-e-101.out', None, 330); teB = pick('test-e-102.out', r\"^seed|largest N' met\", 330)",
    "teA = pick('test-e-101.out', None, 420); teB = pick('test-e-102.out', r\"^seed|largest N' met\", 420)")
sub("assert '@@' not in NEW_TESTS\n",
    """import glob
best_mod = {}
for f in sorted(glob.glob(D + 'srch-*.out') + glob.glob(D + 'srch2-*.out')):
    if 'nprime' in f: continue
    for l in open(f):
        if l.startswith('best of each run'):
            for mm in re.finditer(r'Z_(\\d+) (\\d+): (\\d+) runs', l):
                best_mod[int(mm.group(1))] = max(best_mod.get(int(mm.group(1)), 0), int(mm.group(2)))
above = sorted(n for n, c in best_mod.items() if c > 4044); not945 = sorted(n for n in best_mod if n % 945)
assert above and all(n % 945 == 0 for n in above) and max(best_mod[n] for n in above) == 4046 and max(best_mod[n] for n in not945) == 4044
NEW_TESTS = NEW_TESTS.replace('@@MODSENT@@', 'In all my searches for the whole count (the files `srch-*.out` and `srch2-*.out`, by their lines "best of each run") the largest count met on a modulus that 945 does not divide is 4044 (such moduli searched: %s), and more than 4044, namely 4046, was met only on %s.' % (', '.join('Z_%d' % n for n in not945), ', '.join('Z_%d' % n for n in above)))
assert '@@' not in NEW_TESTS
for f, want33 in (('test-66-pairs-201.out', True), ('test-66-pairs-202.out', False)):
    line = [l for l in rd(f).splitlines() if 'climbs that ended at 56' in l][0]
    items = re.findall(r"\\(\\('(\\([\\d, ]+\\)|None)', (\\d+|None), '(\\([\\d, ]+\\)|None)', (\\d+|None)\\), (\\d+)\\)", line); assert items, f
    has33 = False
    for ka, ja, kb, jb, k in items:
        assert ja != jb and {ka, kb} <= {'(2, 2, 2)', '(3, 3)'} and '(2, 2, 2)' in (ka, kb), (f, ka, ja, kb, jb)
        has33 |= '(3, 3)' in (ka, kb)
    assert has33 == want33, f
""")
sub("o201 = rd('test-66-pairs-201.out') + rd('test-66-pairs-202.out'); assert \"'(3, 3)', 3\" in o201 or \"'(3, 3)', 2\" in o201\n", "")
sub("# the numbers of runs named in part 7\nimport glob\n", "# the numbers of runs named in part 7\n")
sub("rep('part 0: five places (third report, change 4)',",
    """rep('part 0: the credit of Lemma R14 (first report, change 3)',
 "Lemma R14 (Lemma R of T12 for fourteen elements at divisors prime to 3),",
 "Lemma R14 (Q3's Remark 6.1 for fourteen elements at divisors prime to 3, read as T12's Lemma R reads it and continued as T13's Lemma F (Fc) continues it: the credit changed after the first referee's report),")
rep('part 0: five places (third report, change 4)',""")
sub("and the edits `edit9.py`, `edit10.py`;", "and the edits `edit9.py` to `edit12.py`;")
open(p, 'w').write(s); print('edited')
