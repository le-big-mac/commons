# Referee j22a, second look: (1) the two required replacements R3 and R4 of T20's first referee's
# second report against T20's final text and its second-look copy; (2) three lemmas of T18 in
# T18 as returned; (3) the quotation of Remark 18 in the revised text against the whole remark.
import re
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()
rep = rd(E + 'round20/report-referee-t20a-2.md')
fin = norm(rd(E + 'round20/t20/result.final.md')); sec = norm(rd(E + 'round20/t20/result.as-at-second-look.md'))
for tag in ('R3', 'R4'):
    m = re.search(r'\*\*' + tag + r'\. REQUIRED\*\*[^\n]*\nOld: ``(.*?)``\nNew: ``(.*?)``', rep, re.S)
    assert m, tag
    old, new = norm(m.group(1)), norm(m.group(2))
    print('%s: Old in the second-look copy: %s; Old in the final text: %s; New in the final text: %s; New in the second-look copy: %s'
          % (tag, old in sec, old in fin, new in fin, new in sec))
    assert old in sec and old not in fin and new in fin and new not in sec
print('ASSERTED: both replacements are made word for word in T20\'s final text and are not in its copy as at the second looks')
L = [l for l in rd(E + 'round20/t20/result.final.md').split('\n') if l.startswith('**Remark 18 (')]
assert len(L) == 1
whole = norm(L[0])
J = rd(E + 'roundj/j22/result.as-at-second-look.md').split('\n')
q = [norm(l[2:]) for l in J if l.startswith('> **Remark 18 (')]
assert len(q) == 1 and whole.startswith(q[0])
rest = whole[len(q[0]):].strip()
print('the quotation of Remark 18 is the remark from its beginning; what the remark has after the quotation ends (%d words):' % len(rest.split()))
print('   «' + rest + '»')
assert 'for the last sentence Lemmas P88′ and P106′ of this text' in q[0]
print('ASSERTED: the quoted "Given" has "for the last sentence Lemmas P88′ and P106′ of this text", and the remark\'s last sentence is not in the quotation')
for name in ('as-returned', 'final'):
    t = rd(E + 'round19/t18/result.%s.md' % name)
    print('T18 %s: "Lemma N18" %d times, "Lemma 15s" %d, "Lemma P106" %d, "Lemma P88" %d, "Lemma L153" %d'
          % (name, t.count('Lemma N18'), t.count('Lemma 15s'), t.count('Lemma P106'), t.count('Lemma P88'), t.count('Lemma L153')))
t20r = norm(rd(E + 'round20/t20/result.as-returned.md'))
print('T20 as returned has "T18\'s Lemmas P106 and P88":', "T18's Lemmas P106 and P88" in t20r, '; has "(10,6,4): 35558":', '(10,6,4): 35558' in t20r,
      '; has the sentence "By the Rules alone, with Lemma N20: 35 closed":', 'By the Rules alone, with Lemma N20: 35 closed' in t20r)
