"""rlib.py: proportional forms are made equal (each form divided by the gcd of its entries), and the candidates are
checked by matrix products only once they are few (a memory error on one multiset of family F otherwise)"""
s = open('rlib.py').read()
a = "    W = W * np.sign(W[first, np.arange(W.shape[1])])\n    W = np.unique(W, axis=1)\n"
b = "    W = W * np.sign(W[first, np.arange(W.shape[1])])\n    W = W // np.gcd.reduce(np.abs(W), axis=0)\n    W = np.unique(W, axis=1)\n"
assert a in s; s = s.replace(a, b)
old = '''        for w in forms[1:65]:
            if len(cand) == 0:
                break
            cand = self.zeros_among([int(x) for x in w], cand)
        if len(forms) > 65 and len(cand):
            # the remaining forms on the remaining candidates, exactly, by matrix products
            F = forms[65:]
'''
new = '''        k = 1
        while k < len(forms) and len(cand) and (k < 65 or len(cand) > 200000):
            cand = self.zeros_among([int(x) for x in forms[k]], cand)
            k += 1
        if k < len(forms) and len(cand):
            # the remaining forms on the remaining candidates, exactly, by matrix products
            F = forms[k:]
'''
assert old in s; s = s.replace(old, new)
open('rlib.py', 'w').write(s)
print('RESULT: rlib.py patched (forms divided by their gcd; matrix products only on at most 200000 candidates)')
