"""Second version of the weights (the items 'g constant' sharpened: a further occupied row costs 1/2 in every case)."""
import re
def sub(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old, s.count(old)); open(fn, 'w').write(s.replace(old, new))
sub('test_J.py', "    return (p - 1) * Fr(1, 2**(p - 2)) * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (1 if k >= 2 else 0) + (k - 1))",
    "    e = Fr(1, 2**(p - 2))\n    return (p - 1) * e * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0) + (k - 1) * (1 + e) / 2)")
sub('sums_joint.py', "def W_alpha(p, q, k): return (p - 1) * Fr(1, 2**(p - 2)) * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (1 if k >= 2 else 0) + (k - 1))",
    "def W_alpha(p, q, k):\n    e = Fr(1, 2**(p - 2))\n    return (p - 1) * e * Fr(1, 4**(q - 2)) * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0) + (k - 1) * (1 + e) / 2)")
sub('sums_joint2.py', "        return (p - 1) * Fr(1, 2**(p - 2)) * (H6 * Fr(1, 2**(k - 1)) * (1 + (1 if k >= 2 else 0)) + (2 * (k - 1) * H7 * Fr(1, 2**(k - 2)) if k >= 2 else 0))",
    "        e = Fr(1, 2**(p - 2))\n        return (p - 1) * e * (H6 * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0)) + ((k - 1) * H7 * Fr(1, 2**(k - 2)) * (1 + e) if k >= 2 else 0))")
sub('test_k2.py', "def W_alpha2(p, q, k): return (p - 1) * Fr(1, 2**(p - 2)) * (H6 * Fr(1, 2**(k - 1)) * (1 + (1 if k >= 2 else 0)) + (2 * (k - 1) * H7 * Fr(1, 2**(k - 2)) if k >= 2 else 0))",
    "def W_alpha2(p, q, k):\n    e = Fr(1, 2**(p - 2))\n    return (p - 1) * e * (H6 * Fr(1, 2**(k - 1)) * (1 + (e if k >= 2 else 0)) + ((k - 1) * H7 * Fr(1, 2**(k - 2)) * (1 + e) if k >= 2 else 0))")
print("patched")
