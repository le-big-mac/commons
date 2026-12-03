def rep(fn, old, new):
    s = open(fn).read()
    assert s.count(old) == 1, (fn, old[:50], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
rep('part3-proofs.md', "applied to the decoration D′_d on Z_d, gives P(N_d) ≤ W(k) as well; W depends on k only,",
    "applied to the decoration D′_d on Z_d, gives P(N_d(D′_d), v_d ≡ r_d) ≤ W(k) as well (P2 writes N_d for the event with the parity: \"N_d := { v_d is new at d and v_d ≡ r (mod 2) }\"); W depends on k only,")
rep('part1-setting.md', "Lemma J (ii): if NS(p, a) holds, P(N_d) ≤ W_α(k) for d = p^a q^b;",
    "Lemma J (ii): if NS(p, a) holds, P(N_d) ≤ W_α(k) for d = p^a q^b, where P2 writes \"N_d := { v_d is new at d and v_d ≡ r (mod 2) }\" (my N_d is without the parity, which I write beside it);")
