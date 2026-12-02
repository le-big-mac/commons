"""H24, after the reports: the changes of the programs (nothing is written unless every replacement applies)."""
FILES = {}
cur = None
def load(f):
    global cur
    cur = f
    if f not in FILES: FILES[f] = open(f).read()
def rep(a, b, cnt=1):
    assert FILES[cur].count(a) == cnt, (cur, a[:90], FILES[cur].count(a)); FILES[cur] = FILES[cur].replace(a, b)
# ---------------- the table ----------------
load('tabh24.py')
rep("C5 = {(((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2, 2, 2), 3): 1202,", "C5 = {(((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2, 2, 2), 3): 254 + 20 + 6,      # 280 since the reports (both referees); as returned 1202\n     ")
rep("assert sorted(b for b, p, nm in best['C5']) == [2016 + 420 + 2056, 2016 + 1202 + 2056] == [4492, 5274] and all(p == 2016 for b, p, nm in best['C5'])",
    "assert sorted(b for b, p, nm in best['C5']) == [2016 + 280 + 2056, 2016 + 420 + 2056] == [4352, 4492] and all(p == 2016 for b, p, nm in best['C5']) and 2016 + 1202 + 2056 == 5274 and top['C5'] == 4492")
rep("say('with T15\\'s 1204 for 1202 (OTHERS = 14574): case C at most', maxPC + 14574, '; case C5 at most', 2016 + 1204 + 2056)", "say('with T15\\'s 1204 for 1202 (OTHERS = 14574): case C at most', maxPC + 14574, '; case (a) at most 14574 ; case C5 does not move (since the reports)')")
rep("    INFO[(full, lam, g)] = dict(case=c, P=P, bound=bound, X=(X if c in ('E+', 'M') else (16 if c == 'O24' else None)), T=(T if c == 'E+' else 0), MIX=(MIX if c == 'C5' else 0))\n",
    "    INFO[(full, lam, g)] = dict(case=c, P=P, bound=bound, X=(X if c in ('E+', 'M') else (16 if c == 'O24' else None)), T=(T if c == 'E+' else 0), MIX=(MIX if c == 'C5' else 0))\n"
    "    if c == 'E+': INFO[(full, lam, g)]['T32'] = (T // 34 * 32 if (big and big[0] == 14) else T)       # with N24's Proposition T24 (a): 32 for 34 at a class of fourteen\n"
    "    if c in ('C', 'C5'):                             # Statement 4c: T'' is empty, and without a live level below i: Pure_i and A(B)\n"
    "        assert all(t[0] + t[4] <= 10 for t in full) and all(u <= 10 for u in lam), (full, lam)\n"
    "        INFO[(full, lam, g)]['nolow'] = P + A24\n")
rep("say('all assertions hold')\n", '''# ---- after the reports ----
assert max(v['nolow'] for v in INFO.values() if v['case'] == 'C') == 1680 + 2056 == 3736 and max(v['nolow'] for v in INFO.values() if v['case'] == 'C5') == 2016 + 2056 == 4072
S14 = (((2, 2, 2, 2, 2),), (14,), 1)
assert INFO[S14]['T'] == 1088 and INFO[S14]['T32'] == 1024 and 6864 + 1024 + 68 + 2056 == 10012 and all(v['T32'] == v['T'] for k, v in INFO.items() if v['case'] == 'E+' and k != S14)
heavypure = sorted(tool1(full, lam) for (full, lam, g), cc in case.items() if cc == 'heavy')
assert len(heavypure) == 13 and heavypure[0] == 22880 and heavypure[-1] == 28872 and 22880 - 1 == 22879 and 17440 + 1 == 17441 and 30928 - 17440 == 13488
# a modulus prime to 77: A(B) is empty (N24's Proposition B24); N_7 and N_11 are empty
p77 = dict(E24=ptt, M=max(p + (b - p - A24) for b, p, nm in best['M']), O24=12870 + 16, Eplus=top['E+'] - A24, V=maxPC2, C5=2016 + 420, C=maxPC + 330 + 26 + 8, a=330 + 26 + 8)
assert p77['E24'] == 15384 and p77['M'] == 10296 + 12 and p77['Eplus'] == 8960 and p77['C5'] == 2436 and p77['C'] == 2044 and p77['a'] == 364 and max(v for k, v in p77.items() if k != 'E24') == 12886 < 15384
assert 12870 + 924 + 252 + 20 + 6 == 14072 and 14572 - 14072 == 500
# the reading aid of part 0 (the planner's numbers, which are unproved; only the arithmetic is held here)
assert (24868 - 17440) % 4 == 0 and 33240 + (24868 - 17440) // 4 == 35097 and 13068 + 17440 == 30508 and 13068 + 24868 == 37936 and 39722 - 30508 == 9214
say('after the reports: case C5 at most 4492 (X_j at most 280 and 420); cases C and C5 without a live level below i: at most 3736 and 4072; (2^5) with a class of fourteen and Proposition T24: 10012; the least number of pure signings of a heavy list: %d; a modulus prime to 77: at most 15384, every other case at most %d' % (heavypure[0], max(v for k, v in p77.items() if k != 'E24')))
say('all assertions hold')
''')
# ---------------- the checks ----------------
load('h24lib.py')
rep("    if n % 7: assert NP <= 15392, ('Statement 6 (e), prime to 7', B, n, NP)\n",
    "    if n % 7: assert NP <= 15392, ('Statement 6 (e), prime to 7', B, n, NP)\n    if n % 7 and n % 11: assert NP <= 15384, ('Statement 6 (e), prime to 77', B, n, NP)\n")
rep("        assert out['high'] <= info['T'], ('E+: higher levels', B, n, out['high'], info['T'])\n",
    "        assert out['high'] <= info['T'], ('E+: higher levels', B, n, out['high'], info['T'])\n        assert out['high'] <= info['T32'], ('E+: higher levels, with Proposition T24', B, n, out['high'], info['T32'])\n")
rep("""        assert (N5 == PURE[i]).all(), ('C: pure signings at another level', B, n)
        assert NP <= info['P'] + 14572, ('C: bound', B, n)
""", """        assert (N5 == PURE[i]).all(), ('C: pure signings at another level', B, n)
        assert NP <= info['P'] + 14572, ('C: bound', B, n)
        # Statement 4c (after the reports): T'' empty, nothing above i; N' in Pure_i, A(B) and the signings at the live levels below i
        below = [k for k in live5 if k < i]
        assert not HIGH.any() and out['tpp'] == 0, ('C: T\\'\\' or a higher level', B, n)
        XL = np.zeros_like(F0)
        for k in below: XL |= LEV[k]
        XL &= nz
        assert not (NPs & ~A & ~PURE[i] & ~XL).any(), ('C: the cover of Statement 4c', B, n)
        out['mixC'] = 2 * int(XL.sum()); out['below'] = len(below)
        if not below: assert NP <= info['nolow'] <= 3736, ('C: no live level below', B, n, NP)
""")
rep("        assert NP <= info['bound'], ('C5: bound', B, n)\n", "        assert NP <= info['bound'], ('C5: bound', B, n)\n        if not below: assert NP <= info['nolow'] <= 4072, ('C5: no live level below', B, n, NP)\n")
# ---------------- the families ----------------
load('testh24.py')
rep("        return crt([x for c in classes for x in c], r7, [0] * 24), S\n", "        return crt([x for c in classes for x in c], r7, by_sizes(L11, 11) if (q11 > 1 and rng.random() < 0.5) else [0] * 24), S\n")
rep("    if 'mix' in o: mixseen[o['struct']] = max(mixseen[o['struct']], o['mix'])\n",
    "    if 'mix' in o: mixseen[o['struct']] = max(mixseen[o['struct']], o['mix'])\n    if 'mixC' in o:\n        cstat['n'] += 1; cstat['low'] += (1 if o['below'] else 0); cstat['mix'] = max(cstat['mix'], o['mixC'])\n        if not o['below']: cstat['nolow'] = max(cstat['nolow'], o['NP'])\n")
rep("smx = defaultdict(int); mixseen = defaultdict(int)\n", "smx = defaultdict(int); mixseen = defaultdict(int); cstat = Counter()\n")
FILES['testh24.py'] += '''if cstat['n']: print('   case C, Statement 4c: %d multisets, %d of them with a live level of 5 below i; the largest number of signings outside F_0 at divisors with a lower live level of 5: %d ; the largest |N\\'| without a live level below: %d' % (cstat['n'], cstat['low'], cstat['mix'], cstat['nolow']))
'''
for f, t in FILES.items(): open(f, 'w').write(t)
print('rev1 made in %d files' % len(FILES))
