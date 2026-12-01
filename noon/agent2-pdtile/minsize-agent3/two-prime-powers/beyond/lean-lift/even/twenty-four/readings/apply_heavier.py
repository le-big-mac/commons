"""Section 42, after my own exact counts of the multiset for thirty-two elements with more elements at one residue
(twenty-four/heavier2.out; exactmulti.py): the two rows marked (*) leave the first table and a second table has
thirty-four to fifty-four elements; the sentences that spoke of thirty-four and thirty-six, or of thirty-eight and
forty, are changed to fit; the reader's offered finding 10 is made in this form.  Numbers from final24.json.
Run once, after apply_first_reading.py.   usage: apply_heavier.py"""
import io, json, os, re
F = json.load(open(os.path.expanduser('~/lean/lift-check/even/twenty-four/final24.json'))); H = list(range(34, 56, 2)); assert all(F[str(m)]['heavier'] for m in H) and sorted(int(k) for k in F) == [24, 26, 28, 30, 32] + H
PIC = {r['m']: r['example_scaled'] for r in json.load(open(os.path.expanduser('~/signspicture/v11/data.json')))['rows']}
h2 = open(os.path.expanduser('~/lean/lift-check/even/twenty-four/heavier2.out')).read(); v56 = float(re.search(r'(?m)^56 elements .*?= (0\.\d+) ; the picture has (0\.\d+) ; not above', h2).group(1)); assert round(PIC[56], 6) == 0.937602 and v56 < PIC[56] and F['54']['scaled'] > PIC[54]
x, mu54 = F['54']['heavy']; assert x == 7746624 and mu54 == 24 and F['34']['heavy'] == [x, 4]
rep_reader = io.open('report-reader.md', encoding='utf-8').read()
for m, c in ((38, 41791659416), (40, 162941559884), (42, 636088802324), (44, 2485973487774), (46, 9725771229140), (48, 38085706616108), (50, 149271441847012)): assert F[str(m)]['count'] == c and str(c) in rep_reader, m     # the reader's seven counts for 38 to 50 are mine
f = 'section-42.draft.md'; s = io.open(f, encoding='utf-8').read(); done = []
def rep(a, b, tag):
    global s
    assert s.count(a) == 1, (tag, s.count(a), a[:70]); s = s.replace(a, b); done.append(tag)
L = s.split('\n'); k = [i for i, l in enumerate(L) if l.startswith('| 34 (*) |') or l.startswith('| 36 (*) |')]; assert len(k) == 2 and k[1] == k[0] + 1
del L[k[0]:k[1] + 1]; s = '\n'.join(L); done.append('the two rows marked (*) taken out of the first table')
tab = ['| elements (*) | at the residue %d | bad signings (exact) | times √m / 2^m | the picture had |' % x, '|---|---|---|---|---|'] + ['| %d | %d | %d | %.5f | %.5f |' % (m, F[str(m)]['heavy'][1], F[str(m)]['count'], F[str(m)]['scaled'], PIC[m]) for m in H]
rep("For thirty-eight and forty elements the picture's family has 0.93702 and 0.93710, below the row for thirty-six: nobody has looked there. The multisets themselves:",
    "The multisets themselves (the table (*) follows them):", 'the sentence on thirty-eight and forty (the reader\'s offered 10, made otherwise)')
rep("| 34, 36 (*) | 54729675 | the sixteen of the row above, with four and with six elements at 7746624 |", "| 34 to 54 (*) | 54729675 | the sixteen of the row above, with 4, 6, …, 24 elements at 7746624 |", 'the row of the second table')
a = "**Why I looked, and the first find.**"
rep(a, "(*) For thirty-four to fifty-four elements, the multiset for thirty-two with more elements at one of its residues (of the sixteen residues the best for thirty-four, by sixteen exact counts; no other search was made for these sizes):\n\n" + '\n'.join(tab) + "\n\nFrom fifty-six elements on the picture's family is ahead of this multiset with more elements at that residue (at fifty-six: %.5f against %.5f), and the picture keeps the family there. The counts of this table are by `exactmulti.py` (the exact count for residues with multiplicities); for thirty-eight to fifty elements this section's reader had counted the same seven multisets with its own program, with the same numbers.\n\n" % (PIC[56], v56) + a, 'the table (*) with its two sentences')
rep("for thirty-four and thirty-six, marked (*), the table has the multiset for thirty-two with four and with six elements at one of its residues (the best of the sixteen for thirty-four, by sixteen exact counts, and the same one for thirty-six), for which no other search was made.",
    "for thirty-four to fifty-four elements a second table, marked (*), has the multiset for thirty-two with more elements at one of its residues, for which no other search was made.", '"In short"')
rep("even numbers of elements from twenty-four to thirty-six: larger counts", "even numbers of elements from twenty-four to fifty-four: larger counts", 'the heading')
rep("The picture has new markings for twenty-four to thirty-six marks (its twelfth version).", "The picture has new markings for twenty-four to fifty-four marks (its twelfth version).", '"What it changes above"')
rep("Searches for thirty-four elements and more (the two rows marked (*) are the multiset for thirty-two with more elements at one residue; from thirty-eight on the picture keeps section 21's family).", "Searches for thirty-four elements and more (the rows marked (*) are the multiset for thirty-two with more elements at one residue; from fifty-six on the picture keeps section 21's family).", '"What is not done"')
io.open(f, 'w', encoding='utf-8').write(s)
o = io.open('owner-note42.txt', encoding='utf-8').read(); a = "is a little higher from twenty-four to thirty-six marks (its twelfth version)"; assert o.count(a) == 1
io.open('owner-note42.txt', 'w', encoding='utf-8').write(o.replace(a, "is a little higher from twenty-four to fifty-four marks (its twelfth version)")); done.append('owner-note42.txt: to fifty-four marks')
print('\n'.join(done)); print(len(done), 'changes')
