# one-off edit of my own row20.py (fourth form): a third claim of the referee's (E) is asserted on every multiset with 34434
# under (4,4,4,4,4): P and P' lie in ONE class modulo 7^l (so P u P' is a class of four of 7 as well as a class of 5).
p = 'row20.py'
s = open(p).read()
old = '''            chk(fill, "R20'': 34434 but P and P' do not fill a class of 5")
'''
new = '''            chk(fill, "R20'': 34434 but P and P' do not fill a class of 5")
            if f7 is not None:
                l7 = f7[0]
                chk(len({b % 7 ** l7 for b in B[16:20]}) == 1, "REFEREE'S CLAIM (E): 34434 but P and P' are not in one class modulo 7^l")
                out['same7'] = len({b % 7 ** l7 for b in B[16:20]}) == 1
'''
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
print("row20.py: fourth form")
