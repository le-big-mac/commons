"""tally.py: the final tally of my findings and three last look-ups.  Reads only."""
import re
R = '/home/agent3/pq2/rule-drafts/round-sec46/'; D = '/home/agent3/lean/lift-check/even/round24d/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '')
S = open(R + 'section-46.draft.md', encoding='utf-8').read()
print('Old 8b once:', S.count('The second looks found what a revision of an hour leaves:'))
h = norm(open(D + 'r20h/result.final.md', encoding='utf-8').read()); z = norm(open(D + 'z20b/result.final.md', encoding='utf-8').read())
print('r20h "have been read by nobody as made":', h.count('have been read by nobody as made'))
print('z20b "Without three classes of even sizes this fails":', z.count('Without three classes of even sizes this fails'))
print('r20h "None of these was a failure of a statement":', h.count('None of these was a failure of a statement'))
F = {1: ('R', 'S'), 2: ('R', 'S'), 3: ('R', 'SS'), 4: ('R', 'SSS'), 5: ('R', 'SS'), 6: ('R', 'SSO'), 7: ('R', 'S'), 8: ('R', 'SS'),
     9: ('R', 'S'), 10: ('R', 'S'), 11: ('R', 'S'), 12: ('R', 'S'), 13: ('R', 'S'), 14: ('R', 'O'), 15: ('R', 'S'), 16: ('R', 'S'),
     17: ('R', 'S'), 18: ('R', 'S'), 19: ('R', 'P'), 20: ('R', 'P'), 21: ('R', 'I'), 22: ('R', 'IP'),
     23: ('O', 'S'), 24: ('O', 'S'), 25: ('O', 'S'), 26: ('O', 'S'), 27: ('O', 'S'), 28: ('O', 'S'), 29: ('O', 'S'), 30: ('O', 'SS'),
     31: ('O', 'SI'), 32: ('O', 'S'), 33: ('O', 'OO'), 34: ('O', 'SP'), 35: ('O', 'SS')}
for mark, name in (('R', 'required'), ('O', 'offered')):
    ks = [k for k, v in F.items() if v[0] == mark]
    print(name, 'findings:', len(ks), '(%d to %d)' % (min(ks), max(ks)), ' replacements:', sum(len(F[k][1]) for k in ks),
          {c: sum(F[k][1].count(c) for k in ks) for c in 'SPIO'})
print('all findings:', len(F), ' all replacements:', sum(len(v[1]) for v in F.values()))
