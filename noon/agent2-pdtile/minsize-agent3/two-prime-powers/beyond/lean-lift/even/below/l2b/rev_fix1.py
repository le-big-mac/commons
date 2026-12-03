# rev_fix1.py -- three anchors of revise_l2b.py made unique (the quoted output block holds the same rooms)
p = 'revise_l2b.py'
s = open(p).read()
R = [("sub('(room 0.010973)', '(room 0.010972)')", "sub('**(f′)2a** (room 0.010973)', '**(f′)2a** (room 0.010972)')"),
     ("sub('(room 0.173136;', '(room 0.173135;')", "sub('and (f′)2b** (room 0.173136;', 'and (f′)2b** (room 0.173135;')"),
     ("sub('(room 0.173136)', '(room 0.173135)')", "sub('took its place (room 0.173136)', 'took its place (room 0.173135)')"),
     ("QNPROOF = q('N', 'from the PROOF of sb')", "QNPROOF = q('N', \"from the PROOF of sb's Theorem 5 (iii)\")")]
for a, b in R:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w').write(s)
print('fixed')
