s/^M = 19$/M = int(sys.argv[4]) if len(sys.argv) > 4 else 19\nQS = [q for q in (11, 13, 17, 19) if q <= M]\nXS = [q for q in (13, 17, 19, 23, 29) if q > M]/
s/assert len(Sq) >= 2 \* q - 19 and len(Sq) >= 3/assert len(Sq) >= 2 * q - M and len(Sq) >= 2/
s/for q in (11, 13, 17, 19):/for q in QS:/
s/any(ex\[q\] for q in (11, 13, 17, 19))/any(ex.get(q) for q in QS)/
s/for q in (23, 29):/for q in XS:/
s/Z = {q: set() for q in (11, 13, 17, 19)}/Z = {q: set() for q in QS}/
s/nT = 1 if q < 19 else 0/nT = 1 if q < M else 0/
s/nT = min(19 - q, rnd.choice(\[0, 0, 1, 1, 2, rnd.randint(0, 19 - q)\])) if mode == 'deep' else rnd.randint(0, 19 - q)/nT = min(M - q, rnd.choice([0, 0, 1, 1, 2, rnd.randint(0, M - q)])) if mode == 'deep' else rnd.randint(0, M - q)/
s/E = 19 - q - nT /E = M - q - nT /
s/    assert 2 \* len(allbad) <= 65526, /    assert M != 19 or 2 * len(allbad) <= 65526, /
s/assert k in (0, 2), /assert (k + M) % 2 == 1, /
s/    c5 = conds8\['iv'\] and /    c5 = M == 19 and conds8['iv'] and /
s/        assert cnt <= 65524, /        assert M != 19 or cnt <= 65524, /
s/modulus with 23 or 29'\] += (23 in fac or 29 in fac)/modulus with a further prime'] += any(q in fac for q in XS)/
