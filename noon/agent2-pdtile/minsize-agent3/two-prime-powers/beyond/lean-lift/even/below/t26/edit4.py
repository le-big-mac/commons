# edit4.py : edits of assemble26.py and of the source text (run once)
p = 'assemble26.py'
s = open(p, encoding='utf-8').read()
old = "src = text(os.path.join(HERE, 'text26.src.md'))\n"
new = '''# ---- R's numbers for rule D (its part 0, item 1), held against my functions
import rowsa26 as A
import rowsb26 as B
env.size = None
for (x, y, z), wd, wo in (((11, 11, 11), 28179404, 41251562), ((13, 11, 11), 105792272, 155267816), ((12, 12, 12), 212413504, 535425536)):
    assert one(r'from (%d) to %d in the row \\(%d,%d,%d\\)' % (wo, wd, x, y, z), R.replace('falls from 41251562', 'from 41251562').replace(' and from ', ' from ').replace(', from ', ' from ')) == str(wo)
    for fn in (lambda o: B.sprime(env, x, y, z, o)[0], lambda o: A.s_prime(env, (x, y, z), o)):
        assert fn(A.Opt(D=True)) == wd and fn(A.Opt(D=False)) == wo, (x, y, z)
t12 = [t for t in full[36]['rows'] if t['split'] == (12, 12, 12)][0]
assert full[36]['limit'] - Z(36) - t12['E'] - t12['II'] - t12['III'] == 443824414 and '443824414 with it' in R
print('RESULT rule D in (11,11,11), (13,11,11), (12,12,12): the bounds for S\\' with and without it are the numbers of R; (12,12,12) leaves 443824414 for N\\': holds')
nres = nfail = 0
for f in ('table26.out', 'more26.out', 'ucalc26.out'):
    for line in text(os.path.join(HERE, f)).split('\\n'):
        if line.startswith('RESULT'):
            nres += 1
            if 'FAILS' in line:
                nfail += 1
assert nfail == 0 and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'table26.out')) and 'FAILED CHECKS: none' in text(os.path.join(HERE, 'more26.out'))
G['NRES'] = str(nres)
src = text(os.path.join(HERE, 'text26.src.md'))
'''
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)

p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ('@@NRES@@ lines "RESULT" in the three outputs, none of them "FAILS".',
  '@@NRES@@ lines "RESULT" in the outputs of `table26.py`, `more26.py` and `ucalc26.py`, none of them "FAILS".'),
 ('NP(20) (all seven), and NP(16), NP(18), NP(22), NP(24), NP(26), NP(28) in one or two rows each;',
  'NP(20) (all seven), and beside it one of NP(16), NP(18), NP(22), NP(24), NP(26), NP(28) in each row but (10,10,10);'),
 ('smaller in 8 of the 16 rows of its kind at 25, rising to 23 of 30 at 38.',
  'smaller in 8 of the 16 rows of its kind at 25 and in 23 of 30 at 38, and in some rows at every size between.'),
 ('smaller than (R6) in 9 of 36 rows of its kind at 25, 9 of 30 at 26, rising to 30 of 72 at 38. Without it a row of this kind becomes the largest at every size: 26 still closes',
  'smaller than (R6) in 9 of 36 rows of its kind at 25, 9 of 30 at 26, and 30 of 72 at 38. Without it X(m) is larger at every one of the seven sizes: 26 still closes'),
 ('(11,8,6) [(O4): (R6) 386976, (R6″) 380992, III = 590304]', '(11,8,6) [(O4): II = 380992 by (R6″), III = 590304]'),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
