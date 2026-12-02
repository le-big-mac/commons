s = open('frame24.py').read()
old = s[s.index("def level5(B, n):"):s.index("def first_live7(B, n):")]
new = '''def level5(B, n):
    """(i, sizes sorted, class of each element): i is the first level at which B meets more than one class modulo 5^i
    (B lies in one class modulo 5^(i-1)); None if 5 does not divide n or B never parts"""
    i = 1
    while n % 5 ** i == 0:
        cl = sorted(set(x % 5 ** i for x in B))
        if len(cl) > 1:
            lab = [cl.index(x % 5 ** i) for x in B]
            return i, sorted((lab.count(t) for t in range(len(cl))), reverse=True), lab
        i += 1
    return None


'''
s = s.replace(old, new)
old2 = "        cnt = [lab.count(t) for t in range(5)]\n"
new2 = "        cnt = [lab.count(t) for t in range(max(lab) + 1)]\n        res['same5'] = same5\n"
assert old2 in s
s = s.replace(old2, new2)
old3 = "                    assert sizes7 == [4, 4, 4, 4, 4, 2, 2] and classes(B, 11 ** v(11, n)) in ([4] + [2] * 10,) or True\n"
new3 = "                    assert sizes7 == [4, 4, 4, 4, 4, 2, 2] and any(classes(B, 11 ** a) == [4] + [2] * 10 for a in range(1, v(11, n) + 1)), 'N24 (d)'\n"
assert old3 in s
s = s.replace(old3, new3)
old4 = "    if L5 is not None:\n        i, sizes, lab = L5\n"
new4 = "    if L5 is None:\n        # no level of 5 at which B parts: S_5 is empty, and Lemma SP (0) speaks of all of S\n        hr = eta(S_idx); hrb = etab(S_idx)\n        assert len(np.unique(hr)) == len(hr) and len(np.unique(hrb)) == len(hrb), 'Lemma SP (0): eta one-to-one (no 5)'\n        assert aA[hr].all() and aAb[hrb].all(), 'Lemma SP (0): eta(S) in A(A) (no 5)'\n    if L5 is not None:\n        i, sizes, lab = L5\n"
assert old4 in s
s = s.replace(old4, new4)
open('frame24.py', 'w').write(s)
print('RESULT: patched')
