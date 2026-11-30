"""Role K21.  One-off edit of named21.py: three systems for Proposition T3 (1) with d17 = 1 or d19 = 1 together."""
t = open('named21.py').read()
old = '''Bc, nc = make(std + [pieces(17, [T17])]); line('   no 19 in the modulus', Bc, nc, MAXC - 6)
'''
new = old + '''Bc, nc = make(std + [pieces(17, [{0, 6, 12}, {17, 20, 7}]), u19({19, 20})]); line('   17 at ((3,3,1^15); 0) and 19 at ((1^19); 2), c = c\\' = 0', Bc, nc, MAXC - 4)
Bc, nc = make(base + [pieces(11, [T11]), pieces(13, [S3 | S5 | F13s[1]]), pieces(17, [{0, 6, 12}, {17, 20, 7}]), u19({16, 20})]); line('   17 at ((3,3,1^15); 0) and 19 at ((1^19); 2), c = 1, c\\' = 1', Bc, nc, MAXC - 8)
Bc, nc = make(base + [pieces(11, [T11]), pieces(13, [S3 | S5 | F13s[3]]), pieces(17, [T17]), u19({15, 16})]); line('   19 at ((1^19); 2), c = 3, c\\' = 2', Bc, nc, MAXC - 2 - 12 - 4)
'''
assert t.count(old) == 1; t = t.replace(old, new)
open('named21.py', 'w').write(t); print('named21.py edited')
t = open('named21.py').read()
old = '''    print('%s: modulus %d: %d bad signings from the definition = %d by the description (ASSERTED)%s; pairwise disjoint %s, (v) %s, (vi) %s, (vii) %s, (viii) %s, c = %s, c\\' = %s; |Z_q| = %s; structures (sizes of the T-pieces, of the U-pieces) %s; by least divisor %s' % (name, n, tot, r['desc'], '' if want is None else ' = %d as stated (ASSERTED)' % want, r['c4'], bool(r['c5']), bool(r['c6']), r['c7'], r['c8'], r['c'], r['cp'], r['z'], r['shapes'], byd))
'''
new = '''    yn = lambda b: 'yes' if b else 'no'
    print('%s: Z_%d: %d%s; disjoint, (v), (vi), (vii), (viii): %s; c, c\\': %s, %s; |Z_11|, |Z_13|, |Z_17|, |Z_19|: %s' % (name, n, tot, '' if want is None else ' = stated', ' '.join(yn(b) for b in (r['c4'], r['c5'], r['c6'], r['c7'], r['c8'])), r['c'], r['cp'], ', '.join(str(r['z'][q]) for q in (11, 13, 17, 19))))
    FULL.append('%s: modulus %d: %d bad signings from the definition = %d by the description (ASSERTED)%s; structures (sizes of the T-pieces, of the U-pieces) %s; by least divisor %s' % (name, n, tot, r['desc'], '' if want is None else ' = %d as stated (ASSERTED)' % want, r['shapes'], byd))
'''
assert t.count(old) == 1, 'line'; t = t.replace(old, new)
old = '''def line(name, B, n, want=None):
'''
new = '''FULL = []
def line(name, B, n, want=None):
    """one short line to the output (the count from the definition, ASSERTED equal to the count by the description
    and, where a count is stated in the call, to that), and the long line with the structures and the least divisors
    to named21.full.out"""
'''
assert t.count(old) == 1; t = t.replace(old, new)
t = t.rstrip('\n') + '''
open('named21.full.out', 'w').write('\\n'.join(FULL) + '\\n')
print('(in every line above: the count from the definition = the count by the description, ASSERTED; "= stated": = the count that the program states for the system, ASSERTED; the structures and the counts by least divisor of every system: named21.full.out)')
'''
open('named21.py', 'w').write(t); print('named21.py: short lines')
