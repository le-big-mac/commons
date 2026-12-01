"""Section 38, after the second looks of the two readers: the replacements in section-38.draft.md, make_pieces38.py,
make_small38.py, build_sec38.py, index-line38.txt and owner-note38.txt.  The readers' Old and New are taken by program
from the parsed reports (W<i>: an index of findings-words-2.json; N<i>: of findings-numbers-2.json); where I made a
finding otherwise it is said at its place.  Files are written only at the end.  Run once.  usage: apply_second_look.py"""
import io, json, os
WJ = json.load(open('findings-words-2.json')); NJ = json.load(open('findings-numbers-2.json')) if os.path.exists('findings-numbers-2.json') else []
TXT = {}; done = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
def take(src, i, new=None):
    pr = (WJ if src == 'W' else NJ)[i]; assert len(pr['where']) == 1 and pr['where'][0][1] == 1, (src, i, pr['where'])
    rep(pr['where'][0][0], pr['old'], pr['new'] if new is None else new, '%s%d (%s)%s' % (src, i, pr['kind'], '' if new is None else ', made otherwise'))
D, MP, MS, BS, IX, ON = 'section-38.draft.md', 'make_pieces38.py', 'make_small38.py', 'build_sec38.py', 'index-line38.txt', 'owner-note38.txt'
# ================= places that both second looks name: written once
# the sentence on what the referee added (W0, required; N0, required): the numbers reader has read it since, as new
N0 = NJ[0]['new']; assert N0.startswith("What the referee added of its own (") and N0.endswith("(1894192, 1894192 and 1894188).")
take('W', 0, new=N0 + " The claim needs the first two of the referee's additions: by the referee the reader's first reason for the further divisors does not give them, and the reader's first report states the step for 17 and 19 without proof. The referee took one look; it read the statements that the claim is given and none of their proofs, and ran none of my programs or the reader's.")
done.append(MP + ': N0 (REQUIRED), made in the same place as W0')
take('W', 1)
# "In short" (W2, required; N5, offered)
take('W', 2, new="by a multiset that this section's reader of the numbers found and an argument of the same evening, given the texts of this round, read by one referee; two steps of it are that referee's own, and the reader of the numbers read those as new at its second look.")
done.append(D + ': N5 (OFFERED), made in the same place as W2')
# the short forms that gave me a share in the whole argument (W3 to W6, required; N6 and N7, offered)
take('W', 3, new="that none has more is an argument of the same evening: its first step that instance and I found apart, the rest is that instance's; one further instance read it and added two steps of its own, and the first instance read those in turn.")
take('W', 4, new="That no clock does worse is an argument of the same evening: its first step that instance and I found apart, the rest is that instance's; one further instance read it and added two steps of its own, which the first then read in turn;")
take('W', 5, new="and on an argument of that evening that no clock does worse: its first step that instance and I found apart, the rest is that instance's; one further instance read it and added two steps of its own, which the first then read in turn.")
take('W', 6, new="by a multiset and an argument of the reader of the numbers, on an inequality that it and I found apart, read by one referee, which added steps of its own that the reader then read")
done.append(ON + ' and ' + MS + ': N6 and N7 (OFFERED), made in the same places as W3 and W4')
# ================= the words reader's other required changes, as given
for i in range(7, 14): take('W', i)
take('W', 14); done.append(MP + ': N1 (REQUIRED) is the same replacement as W14')
take('W', 15)
# N4 (offered): which copy of my form the records hold
rep(MP, "my form: `lean-lift/even/round23/readings/even-argument.md`; the reader's: its report)", "my form, as the referee read it, with the claim as it was worded before the referee's required changes: `lean-lift/even/round23/readings/even-argument.md`; the reader's: its report)", 'N4 (OFFERED), on the stretch as W15 left it')
for i in (16, 17, 18): take('W', i)
# ================= offered
take('W', 19); take('N', 3)                      # "Whose it is": the reader's step for 947098; the referee's two pairs and full reason
take('N', 2)                                     # what the reader's reason had and lacked
take('W', 20, new="read by one referee, which added steps of its own that the reader then read as new; so the least share of good signings of twenty-three elements, over all Z_n, is 405901/524288.")
for i in (21, 22, 23, 24): take('W', i)
# ================= the readers' notes without a replacement, in my words
rep(MP, "For the multiset of the box X is at least 8 for every such pattern (my run `look23b.py`, and the reader's),", "For the multiset of the box, reduced modulo 4849845, X is at least 8 for every such pattern (my run `look23b.py`, and the reader's),", 'words S16, first item, mine')
rep(MP, "The tables were computed by the reader and again by the referee.", "The tables were computed by the reader and by the referee (those of the placements for the multisets with 947098 by the referee first, and by the reader at its second look).", 'the numbers reader, point 2, mine')
rep(MS, "the runs for the even moduli. The one line that puts the second and the third text together", "the runs for the even moduli on twice and on four times the odd modulus (the multiset with 1894192 and the argument that no even modulus has more are told in the status line under statement 3: the reader's of the numbers, on an inequality that it and I found apart, with steps of the referee's). The one line that puts the second and the third text together", 'words S16, second item, mine')
rep(MS, "for twenty-two a newer count, and twenty-three exactly: the row of the evening of 30 November]", "for twenty-two a newer count, and twenty-three exactly: the row of the evening of 30 November; \"the last row\" of the bracket before this one is the row of the morning of 30 November, on twenty elements]", 'words S16, third item, mine')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'lines;', len(TXT), 'files')
