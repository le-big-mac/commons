"""Role K21.  One-off edit of test_m21.py after the runs 11 and 12 (kept as test_m21.as-in-runs-11-12.py): the
assertion on the structure in Lemma A (A3), the mode k1 (one or two single elements in the full group of 11), and
the count of the multisets with two single elements there."""
t = open('test_m21.py').read()
def rep(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)
rep('''usage: test_m21.py SEED SECONDS [top|mod]
   top: mostly the structures near the top; mod: as top, with 11, 13, 17, 19 present or absent.''',
    '''usage: test_m21.py SEED SECONDS [top|mod|k1]
   top: mostly the structures near the top; mod: as top, with 11, 13, 17, 19 present or absent;
   k1: the full group of 11 has one or two single elements (structures ((2^10,1); 0), ((3,2^8,1,1); 0), ((2^9,1,1); 1)).''')
rep('''    B, n = setm21.build(rng, exps, disjoint=disjoint, plans=plans)
''', '''    if MODE == 'k1':
        exps.update({11: rng.choice([1, 2]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 1]), 19: rng.choice([0, 1])})
        lv = 2 if (exps[11] == 2 and rng.random() < 0.5) else 1
        st = [(1, (2,) * 10, ()), (2, (3,) + (2,) * 8, ())] + ([(2, (2,) * 9, (1,))] if lv == 2 else [])
        k1, Ts1, Us1 = rng.choice(st); npc = len(Ts1) + len(Us1)
        plans = {11: (lv, k1, Ts1, Us1, tuple(rng.randrange(npc) if rng.random() < 0.7 else None for _ in range(3)), False)}
    B, n = setm21.build(rng, exps, disjoint=disjoint, plans=plans)
''')
rep('''    if 11 in L and L[11][4] == 2: n_two11 += 1
''', '''    if 11 in L and L[11][4] == 2:
        n_two11 += 1; assert shape(11) == ([11], []), ('(A3): the structure', B, n)
    if 11 in L and len(L[11][1]) == 2: n_k2 += 1
''')
rep('''n_all = n_disj = n_notdisj = n_deep = n_two11 = n_k1 = n_u1 = n_max = 0;''', '''n_all = n_disj = n_notdisj = n_deep = n_two11 = n_k1 = n_k2 = n_u1 = n_max = 0;''')
rep('''print('  two live levels of 11: %d multisets; one single element in the full group of 11 (structure ((2^10,1); 0)): %d; a U-piece of one element (then Z_q empty: asserted): %d cases' % (n_two11, n_k1, n_u1))''',
    '''print('  two live levels of 11: %d multisets (then the first has structure ((11,1^10); 0): ASSERTED); one single element in the full group of 11 (structure ((2^10,1); 0)): %d multisets; two single elements there: %d; a U-piece of one element (then Z_q empty: asserted): %d cases' % (n_two11, n_k1, n_k2, n_u1))''')
open('test_m21.py', 'w').write(t); print('test_m21.py edited')
