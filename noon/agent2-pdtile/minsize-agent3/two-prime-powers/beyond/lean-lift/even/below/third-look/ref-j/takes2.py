# Do the other final texts carry the OLD forms of what J changed after the second looks, or the new forms word for word?
import re
E = '/home/agent3/lean/lift-check/even/below/'
roles = ['r', 't26', 'sa', 'sb', 'l1', 'n1', 't200', 'l2a', 'l2b', 'e']
def norm(s):
    return re.sub(r'\s+', ' ', s)
T = {}
for r in roles:
    with open(E + r + '/result.final.md', encoding='utf-8') as f:
        T[r] = norm(f.read())
with open(E + 'j/result.final.md', encoding='utf-8') as f:
    J = norm(f.read())
with open(E + 'j/result.as-at-second-look.md', encoding='utf-8') as f:
    JO = norm(f.read())
old_forms = ['such a multiset has only the signings of sum 0', 'and the share 1.182175·c_h for an element', "T24's \"Given\" has smaller numbers, which stay",
             'only the signings of sum 0; referee', 'it is (8.2) and (8.4) applied to the two or four elements that are left when signs cancel.',
             'at r ≤ 24 the bound is', 'only from 5 other elements on', 'the second footing of Remark R', 'what the revision added has been read by nobody']
new_forms = ['the only bad signings of such a multiset are those of sum 0', 'and the share below 1.182175·c_h for an element',
             'has numbers that are no larger (0 against 0 up to eight elements, smaller from ten on), which stay',
             "A line for the table's author", 'so with any number NU(r) that bounds |N| at an odd size, 2·⌊NU(r)/2⌋ bounds it too, and the table can take an even one',
             'the only integer value v ≡ r (mod 2) in V_η(D) is v_1(η)', 'With 1.186869 the corollary gives at m = 32 only h ≥ 29']
print('%-100s' % 'OLD form' + ''.join('%5s' % r for r in roles))
for s in old_forms:
    assert s in JO, s
    print('%-100s' % s[:98] + ''.join('%5d' % T[r].count(s) for r in roles))
print('%-100s' % 'NEW form' + ''.join('%5s' % r for r in roles))
for s in new_forms:
    assert s in J, s
    print('%-100s' % s[:98] + ''.join('%5d' % T[r].count(s) for r in roles))
# t26's blockquotes of J: every stretch after "> " in t26 that begins with a J sentence: check the NU line and the first sentence whole
a = J.index("*A line for the table's author")
b = J.index('*It does not reach:* any bound for NU at an odd size.') + len('*It does not reach:* any bound for NU at an odd size.')
line = J[a:b]
print('\nthe NU line of J (%d chars) stands whole in t26: %s' % (len(line), line in T['t26']))
a = J.index('**Proved here on paper, for every even m')
b = J.index('Theorem V itself.**') + len('Theorem V itself.**')
head = J[a:b]
for r in roles:
    print('the first sentence of J (bold part, %d chars) stands whole in %s: %s ; its opening words there: %d' % (len(head), r, head in T[r], T[r].count('GIVEN Theorem V (a) and (b) of the combination text of kpairs')))
# what t26 says of J's line
for m in re.finditer(r"J's line", T['t26']):
    print('\n[t26] …' + T['t26'][max(0, m.start() - 500): m.end() + 400] + '…')
for m in re.finditer(r'2·⌊NU', T['t26']):
    print('\n[t26, 2·⌊NU] …' + T['t26'][max(0, m.start() - 300): m.end() + 300] + '…')
