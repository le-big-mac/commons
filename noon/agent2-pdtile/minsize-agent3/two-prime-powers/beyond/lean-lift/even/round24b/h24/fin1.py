"""H24, last replacements: the assertion of Statement 3 (e') mended (referee h24b's change 1 of its second report): 1024 is held
against the signings at divisors whose exponent of 5 is a LIVE level above i; 1088 stays for all higher exponents; a family with
levels of 5 above the structure (2,2,2,2,2) with a class of fourteen; the referee's multiset on Z_4375 in after1.py.
Nothing is written unless every replacement applies."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
load('h24lib.py')
rep("        assert out['high'] <= info['T32'], ('E+: higher levels, with Proposition T24', B, n, out['high'], info['T32'])\n",
    """        # Statement 3 (e'): T+ is the set at the LIVE higher levels (mended after the second looks: as it stood, all higher exponents were held against T32)
        HL = np.zeros_like(F0)
        for k in range(i + 1, a5 + 1):
            if k in live5: HL |= LEV[k]
        out['highlive'] = 2 * int((HL & nz).sum())
        assert out['highlive'] <= info['T32'], ('E+: live higher levels, with Proposition T24', B, n, out['highlive'], info['T32'])
        assert NP <= info['P'] + info['T32'] + info['X'] + 2056, ('E+: bound with Proposition T24', B, n)
""")
load('testh24.py')
rep("        elif FAM == 'Eplus':\n", """        elif FAM == 'e14':
            # (2,2,2,2,2) with a class of fourteen at level 2, further digits of 5 above it (Statement 3 (e) and (e'))
            S = (((2, 2, 2, 2, 2),), (14,), 1); mode = rng.choice(['seven', 'seven', 'pairs', 'few', 'class'])
        elif FAM == 'Eplus':
""")
rep("        i = rng.randint(2, a5)\n", "        i = 2 if FAM == 'e14' else rng.randint(2, a5)\n")
rep("    if 'mixC' in o:\n", "    if 'highlive' in o:\n        estat['n'] += 1; estat['with'] += (1 if o['high'] else 0); estat['live'] = max(estat['live'], o['highlive']); estat['all'] = max(estat['all'], o['high'])\n        if o['struct'] == (((2, 2, 2, 2, 2),), (14,), 1): estat['n14'] += 1; estat['np14'] = max(estat['np14'], o['NP'])\n    if 'mixC' in o:\n")
rep("mixseen = defaultdict(int); cstat = Counter()\n", "mixseen = defaultdict(int); cstat = Counter(); estat = Counter()\n")
FILES['testh24.py'] += '''if estat['n']: print("   case E+, Statement 3 (e) and (e'): %d multisets, %d of them with a signing outside F_0 at a divisor with a higher exponent of 5; the largest number of such signings at divisors with a LIVE higher level of 5: %d ; at all higher exponents of 5: %d ; of the structure (2^5) with a class of fourteen: %d multisets, the largest |N'| %d" % (estat['n'], estat['with'], estat['live'], estat['all'], estat['n14'], estat['np14']))
'''
load('after1.py')
rep("assert o['below'] == 1 and o['mixC'] > 0\n", "assert o['below'] == 1 and o['mixC'] == 210\n")
rep("print('%d multisets counted; every expected value asserted' % COUNT[0])\n", '''# referee h24b, second report, change 1: (2,2,2,2,2) with a class of fourteen at level 2, level 3 not live, (4,4,2,2,2) at level 4, on Z_4375:
# 1024 signings at the live higher level, 1088 at all higher exponents of 5 (64 more at 875 = 125 * 7, where level 3 is not live)
B = [0, 0, 1, 126, 626, 640, 640, 876, 1126, 1376, 1876, 1885, 1885, 2001, 2251, 2501, 3001, 3130, 3130, 3376, 3770, 3770, 3876, 4126]
o = show("h24b, second report: 1088 at all higher exponents of 5, 1024 at the live one", B, 4375, 9936, case='E+', high=1088, highlive=1024)
print('   the number of signings outside F_0 at divisors with a higher exponent of 5: %d ; at divisors with a live higher level of 5: %d ; live levels of 5: %s' % (o['high'], o['highlive'], o['live5']))
print('%d multisets counted; every expected value asserted' % COUNT[0])
''')
for f, t in FILES.items(): open(f, 'w').write(t)
print('fin1 made in %d files' % len(FILES))
