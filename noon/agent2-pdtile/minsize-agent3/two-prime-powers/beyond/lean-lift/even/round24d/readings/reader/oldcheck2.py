"""oldcheck2.py: the further 'Old' stretches (exactly once in the source?), and the tally of my findings."""
R = '/home/agent3/pq2/rule-drafts/round-sec46/'
S, P, I, O = 'section-46.draft.md', 'pieces46.md', 'index-line46.txt', 'owner-note46.txt'
T = {f: open(R + f, encoding='utf-8').read() for f in (S, P, I, O)}
OLD = [
 (S, "nothing in it is proved, and nobody has read it but me"),
 (S, "; the eight second reports required 50 more changes, of wording, standing, credit and record."),
 (S, "(1 at even odds)"),
 (O, "nine more texts are being written tonight"),
 (S, "Statement 11, \"every heavy B of the row with a list other than (6,6,4,4,4) has at most 501624\""),
]
for f, old in OLD:
    print('%-22s count %d | %s' % (f, T[f].count(old), old[:80]))
# the tally: finding number -> (mark, replacements by source file)
F = {1: ('R', 'S'), 2: ('R', 'S'), 3: ('R', 'SS'), 4: ('R', 'SSS'), 5: ('R', 'SS'), 6: ('R', 'SSO'), 7: ('R', 'S'), 8: ('R', 'S'),
     9: ('R', 'S'), 10: ('R', 'S'), 11: ('R', 'S'), 12: ('R', 'S'), 13: ('R', 'S'), 14: ('R', 'O'), 15: ('R', 'S'), 16: ('R', 'S'),
     17: ('R', 'S'), 18: ('R', 'S'), 19: ('R', 'P'), 20: ('R', 'P'), 21: ('R', 'I'), 22: ('R', 'IP'),
     23: ('O', 'S'), 24: ('O', 'S'), 25: ('O', 'S'), 26: ('O', 'S'), 27: ('O', 'S'), 28: ('O', 'S'), 29: ('O', 'S'), 30: ('O', 'SS'),
     31: ('O', 'SI'), 32: ('O', 'S'), 33: ('O', 'OO'), 34: ('O', 'SP'), 35: ('O', 'SS')}
req = [k for k, v in F.items() if v[0] == 'R']; off = [k for k, v in F.items() if v[0] == 'O']
print('findings:', len(F), ' required:', len(req), '(%d to %d)' % (min(req), max(req)), ' offered:', len(off), '(%d to %d)' % (min(off), max(off)))
for mark, name in (('R', 'required'), ('O', 'offered')):
    tot = sum(len(v[1]) for v in F.values() if v[0] == mark)
    by = {c: sum(v[1].count(c) for v in F.values() if v[0] == mark) for c in 'SPIO'}
    print(name, 'replacements:', tot, ' by file (section, pieces, index, owner):', by)
