p = 'rtest20.py'
s = open(p, encoding='utf-8').read()
anchor = "    assert exc <= 26, ('S12: |Exc| > 26', exc, info)\n"
assert s.count(anchor) == 1
new = '''    # (N) of Statement 11 (d) and (S) of Lemma Z, for every single signing (asserted from the run zq-408 on)
    arrA = np.array(A, dtype=np.int64)
    def signs(code):
        return np.array([1 if not (code >> j) & 1 else -1 for j in range(M)], dtype=np.int64)
    for idx, d in enumerate(divs):
        fd = rc.factor(d)
        if len(fd) != 2 or 5 not in fd:
            continue
        q = max(fd); k = fd[5]
        if q < 7 or fd[q] not in live[q]:
            continue
        hit = uc[(masks >> np.uint64(idx)) & np.uint64(1) == 1]
        if not len(hit):
            continue
        # the class c of the single elements of the full group of q (for q >= 11)
        cres = None
        if q >= 11:
            l = fd[q]
            for rr, mem in rc.classes(A, q ** (l - 1)).items():
                sub = {}
                for b in mem:
                    sub.setdefault(b % (q ** l), []).append(b)
                if len(sub) == q:
                    singles = [v[0] for v in sub.values() if len(v) == 1]
                    if singles:
                        cres = singles[0] % (5 ** k)
        for code in hit.tolist():
            sg = signs(code)
            if q >= 11 and cres is not None:
                cls = {}
                for b, e in zip(A, sg):
                    cls[b % (5 ** k)] = cls.get(b % (5 ** k), 0) + int(e)
                nz = sum(1 for r5, v in cls.items() if v != 0 and r5 != cres)
                assert nz >= 4, ('S11 (N)', d, nz, info)
                bump('(N): signings checked', 1)
            if k >= 2:
                for j2 in range(1, k):
                    cnt = {}; sm = {}
                    for b, e in zip(A, sg):
                        r5 = b % (5 ** j2)
                        cnt[r5] = cnt.get(r5, 0) + 1; sm[r5] = sm.get(r5, 0) + int(e)
                    for r5 in cnt:
                        if cnt[r5] <= 4:
                            assert sm[r5] == 0, ('Lemma Z (S)', d, j2, info)
                bump('(S): signings checked (bad at p^i 5^j with j >= 2)', 1)
'''
s = s.replace(anchor, new + anchor)
open(p, 'w', encoding='utf-8').write(s)
print('edited 22')
